#!/usr/bin/env python3
"""vfx — 13 efeitos de edição para reels, grátis e locais (só ffmpeg; o silhouette usa o personfx).
Escrito do zero por nós a partir de uma lista de nomes de efeitos (sem código de terceiros).

  vfx list
  vfx <efeito> entrada.mp4 saida.mp4 [--at 1.2,3.4] [--strength 0.6] [--with outro.mp4]
  vfx matchcut a.mp4 b.mp4 saida.mp4 --a-out 2.5 --b-in 0.8 [--flash]
  vfx demo entrada.mp4 pasta/          # renderiza todos os efeitos + um reel com rótulos

Efeitos: flash, lightleak, matchcut, bw, film, lensflare, silhouette, glow, distortion, xray, closer, exclusion
"""
import argparse, json, os, shutil, subprocess, sys, tempfile

FX = {
 "flash": "Flash cut — clarão branco curto nos cortes (deteta cortes sozinho, ou --at)",
 "lightleak": "Light leak — mancha de luz quente a atravessar a imagem (blend screen)",
 "matchcut": "Match cut — corta de A para B no momento em que as formas coincidem (vfx matchcut a b out)",
 "bw": "B&W — preto e branco com contraste",
 "film": "Film overlay — grão, vinheta, cintilação e cor de película",
 "lensflare": "Lens flare — brilho com risco horizontal a passar na imagem",
 "silhouette": "Silhueta — pessoas a negro sobre fundo claro (usa o personfx para encontrar as pessoas)",
 "glow": "Glow — brilho suave nas zonas claras",
 "distortion": "Distortion — glitch: separação RGB, lente e ruído em rajadas (--at ou automático)",
 "xray": "X-Ray — negativo azulado com brilho, estilo raio-X",
 "closer": "Closer — punch-in: zoom rápido para mais perto em --at (por defeito a meio)",
 "hit": "X-ray hit — no tempo da batida corta para a versão raio-X do mesmo fotograma, com caixas de tracking, tremor e flash (vfx hit clip raiox.png out [--music m.mp3] [--labels A,B,C])",
 "beats": "Batidas — encontra as batidas/BPM de uma música para sincronizar cortes (vfx beats musica.mp3)",
 "lowshutter": "Low shutter — arrasto de movimento, como obturador lento",
 "block": "Block transition — bloco de cor (--color) tapa e destapa a imagem em cada --at",
 "frame": "Frame border — moldura de cor (--color)",
 "invert": "Invert — negativo curto em --at (--hit-len)",
 "duotone": "Duotone — duas cores: escuro + --color",
 "letterbox": "Letterbox — barras de cor (--color) que entram em cima e em baixo",
 "box": "Box highlight — caixa de cor à volta de uma zona fixa (--box x,y,w,h de 0 a 1)",
 "track": "Tracking — caixa que segue o que está em --box no 1.º fotograma (sem cortes no clip)",
 "exclusion": "Exclusion overlay — mistura em modo exclusão com outro clip (--with) ou gradiente",
}

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode: sys.exit("ffmpeg falhou:\n" + r.stderr[-2500:])
    return r

def probe(f):
    j = json.loads(subprocess.run(["ffprobe", "-v", "error", "-print_format", "json", "-show_streams", "-show_format", f],
                                  capture_output=True, text=True).stdout)
    v = next(s for s in j["streams"] if s["codec_type"] == "video")
    n, d = v.get("avg_frame_rate", "30/1").split("/"); fps = float(n) / float(d or 1) or 30
    return int(v["width"]), int(v["height"]), float(j["format"]["duration"]), round(fps, 3), any(s["codec_type"] == "audio" for s in j["streams"])

def cuts(f, thr=0.3):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", f, "-vf", f"select='gt(scene,{thr})',showinfo", "-an", "-f", "null", "-"],
                       capture_output=True, text=True)
    return [float(l.split("pts_time:")[1].split()[0]) for l in r.stderr.splitlines() if "pts_time:" in l]

def encode(inputs, fc, out, has_audio, extra_maps=()):
    cmd = ["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", fc, "-map", "[out]"]
    if has_audio: cmd += ["-map", "0:a?", "-c:a", "aac", "-b:a", "160k"]
    cmd += ["-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p", "-movflags", "+faststart", "-shortest", out]
    run(cmd)

def gen_src(expr_r, expr_g, expr_b, W, H, D, fps, small=4):
    w, h = max(64, W // small // 2 * 2), max(64, H // small // 2 * 2)
    return (f"color=black:s={w}x{h}:r={fps}:d={D},format=gbrp,"
            f"geq=r='{expr_r}':g='{expr_g}':b='{expr_b}',scale={W}:{H}:flags=bicubic,format=gbrp")

def build(fx, inp, out, a):
    W, H, D, fps, au = probe(inp)
    s = a.strength
    ins = ["-i", inp]
    at = [float(x) for x in a.at.split(",")] if a.at else None
    if fx == "flash":
        ts = at or cuts(inp) or [D / 2]
        e = "+".join(f"exp(-pow((t-{t:.3f})/0.07,2))" for t in ts)
        fc = f"[0:v]eq=brightness='min(1,{0.9*s+0.1:.2f}*({e}))':contrast='1-0.3*min(1,{e})':eval=frame[out]"
    elif fx == "lightleak":
        cx = f"W*(-0.2+1.4*T/{D})"
        core = f"exp(-(pow(X-{cx},2)+pow(Y-H*(0.25+0.15*sin(T*1.3)),2))/(2*pow(W*0.45,2)))"
        src = gen_src(f"255*{core}", f"150*{core}", f"40*{core}", W, H, D, fps)
        fc = f"{src}[l];[0:v]format=gbrp[v];[v][l]blend=all_mode=screen:all_opacity={0.4+0.5*s:.2f},format=yuv420p[out]"
    elif fx == "bw":
        fc = f"[0:v]hue=s=0,eq=contrast={1+0.3*s:.2f}:brightness=-0.02[out]"
    elif fx == "film":
        fc = (f"[0:v]noise=alls={int(10+20*s)}:allf=t+u,vignette=PI/4.5,"
              f"eq=brightness='0.03*sin(53*t)*sin(17*t)':contrast=1.06:saturation={1-0.35*s:.2f}:eval=frame,"
              f"colorbalance=rs=.06:gs=.02:bs=-.06:rh=.04:bh=-.04[out]")
    elif fx == "lensflare":
        cx, cy = f"(W*(-0.1+1.2*T/{D}))", "(H*0.28)"
        core = f"exp(-(pow(X-{cx},2)+pow(Y-{cy},2))/(2*pow(W*0.035,2)))"
        halo = f"0.35*exp(-(pow(X-{cx},2)+pow(Y-{cy},2))/(2*pow(W*0.16,2)))"
        streak = f"0.8*exp(-pow(Y-{cy},2)/(2*pow(H*0.004,2)))*exp(-pow(X-{cx},2)/(2*pow(W*0.45,2)))"
        ghost = f"0.25*exp(-(pow(X-(W-{cx}),2)+pow(Y-(H-{cy}),2))/(2*pow(W*0.05,2)))"
        tot = f"min(1,{core}+{halo}+{streak}+{ghost})"
        src = gen_src(f"255*{tot}", f"235*{tot}", f"205*{tot}+40*{streak}", W, H, D, fps, small=2)
        fc = f"{src}[l];[0:v]format=gbrp[v];[v][l]blend=all_mode=screen:all_opacity={0.5+0.5*s:.2f},format=yuv420p[out]"
    elif fx == "silhouette":
        if not shutil.which("personfx"): sys.exit("silhouette precisa do personfx (skill person-spotlight)")
        m = os.path.join(tempfile.mkdtemp(prefix="vfx-"), "mask.mp4")
        subprocess.run(["personfx", inp, m, "--fx", "mask"], check=True, stdout=subprocess.DEVNULL)
        ins += ["-i", m]
        fc = (f"[0:v]eq=brightness=0.12:contrast=1.3:saturation=1.2,colorbalance=rs=.12:gs=.05:bs=-.08,format=gbrp[bg];"
              f"color=black:s={W}x{H}:r={fps}:d={D},format=gbrp[k];"
              f"[1:v]scale={W}:{H},format=gray,eq=contrast=2,format=gbrp[m];[bg][k][m]maskedmerge,format=yuv420p[out]")
    elif fx == "glow":
        fc = (f"[0:v]format=gbrp,split[a][b];[b]curves=all='0/0 0.55/0.1 1/1',gblur=sigma={15+25*s:.0f}[g];"
              f"[a][g]blend=all_mode=screen:all_opacity={0.4+0.5*s:.2f},format=yuv420p[out]")
    elif fx == "distortion":
        ts = at or [x for x in [D * 0.2, D * 0.5, D * 0.8]]
        en = "+".join(f"between(t,{t:.2f},{t+0.25:.2f})" for t in ts)
        sh = int(6 + 18 * s)
        fc = (f"[0:v]rgbashift=rh=-{sh}:bh={sh}:gv={sh//3}:enable='{en}',"
              f"lenscorrection=k1={0.15+0.3*s:.2f}:k2=0.1:enable='{en}',noise=alls=35:allf=t:enable='{en}',"
              f"hue=h=20:enable='{en}'[out]")
    elif fx == "xray":
        fc = (f"[0:v]hue=s=0,negate,curves=all='0/0 0.35/0.08 0.7/0.78 1/1',"
              f"colorchannelmixer=rr=0.7:gg=0.95:bb=1.25,format=gbrp,split[a][b];[b]gblur=sigma=12[g];"
              f"[a][g]blend=all_mode=screen:all_opacity={0.35+0.4*s:.2f},format=yuv420p[out]")
    elif fx == "closer":
        t0 = (at or [D / 2])[0]; z = 1 + 0.15 + 0.25 * s
        zt = f"(1+({z-1:.3f})*min(1,max(0,(t-{t0:.3f})/0.12)))"
        fc = (f"[0:v]scale=w='trunc({W}*{zt}/2)*2':h='trunc({H}*{zt}/2)*2':eval=frame,"
              f"crop={W}:{H}:(iw-{W})/2:(ih-{H})/2,setsar=1[out]")
    elif fx == "exclusion":
        if a.with_:
            ins += ["-stream_loop", "-1", "-i", a.with_]
            b = f"[1:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={fps},format=gbrp[b]"
        else:
            b = gen_src(f"128+127*sin(X/W*6.28+T)", f"128+127*sin(Y/H*6.28+T*0.7)", "128+127*cos((X+Y)/W*3.14-T)", W, H, D, fps, small=8) + "[b]"
        fc = f"{b};[0:v]format=gbrp[v];[v][b]blend=all_mode=exclusion:all_opacity={0.3+0.5*s:.2f},format=yuv420p[out]"
    elif fx == "lowshutter":
        n = int(4 + 10 * s)
        fc = f"[0:v]tmix=frames={n}:weights='{' '.join(str(k+1) for k in range(n))}'[out]"
    elif fx == "block":
        ts = at or cuts(inp) or [D / 2]
        x = "+".join(f"if(between(t,{q-.2:.3f},{q+.2:.3f}),{W}*pow((t-{q:.3f})/0.2,3)+10*{W},0)" for q in ts)
        fc = (f"color=0x{a.color}:s={W}x{H}:r={fps}:d={D}[k];[0:v][k]overlay="
              f"x='if(eq({x},0),-{W}*2,{x}-10*{W})':y=0:eval=frame[out]")
    elif fx == "frame":
        fc = f"[0:v]drawbox=x=0:y=0:w=iw:h=ih:color=0x{a.color}:t={int(W*(0.012+0.03*s))}[out]"
    elif fx == "invert":
        en = "+".join(f"between(t,{q:.3f},{q+a.hit_len:.3f})" for q in (at or [D / 2]))
        fc = f"[0:v]format=gbrp,negate=enable='{en}',format=yuv420p[out]"
    elif fx == "duotone":
        c = [int(a.color[k:k+2], 16) for k in (0, 2, 4)]
        r, g, b = (f"{lo}+(min(1,val/190))*({hi}-{lo})" for lo, hi in zip((14, 10, 8), c))
        fc = f"[0:v]format=gray,eq=contrast={1+0.5*s:.2f},format=gbrp,lutrgb=r='{r}':g='{g}':b='{b}',format=yuv420p[out]"
    elif fx == "letterbox":
        bh = int(H * (0.05 + 0.1 * s)); q = (at or [0])[0]
        h = f"{bh}*min(1,max(0,(t-{q})/0.4))"
        fc = (f"color=0x{a.color}:s={W}x{bh}:r={fps}:d={D},split[k1][k2];"
              f"[0:v][k1]overlay=x=0:y='-{bh}+{h}':eval=frame[v1];[v1][k2]overlay=x=0:y='{H}-{h}':eval=frame[out]")
    elif fx == "box":
        x, y, w, h = [float(z) for z in (a.box or "0.3,0.35,0.4,0.25").split(",")]
        en = f":enable='gte(t,{at[0]})'" if at else ""
        fc = f"[0:v]drawbox=x={int(x*W)}:y={int(y*H)}:w={int(w*W)}:h={int(h*H)}:color=0x{a.color}:t={max(3,W//200)}{en}[out]"
    elif fx == "track":
        return track(inp, out, a)
    else:
        sys.exit(f"efeito desconhecido: {fx}")
    encode(ins, fc, out, au)

def track(inp, out, a):
    """Segue a zona --box por semelhança (numpy, em miniatura). Avisa quando perde o alvo."""
    import numpy as np
    W, H, D, fps, au = probe(inp)
    if not a.box: sys.exit("track precisa de --box x,y,w,h (0 a 1, no 1.º fotograma)")
    bx, by, bw, bh = [float(z) for z in a.box.split(",")]
    w, h = 270, max(2, round(270 * H / W / 2) * 2)
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", inp, "-vf", f"fps={fps},scale={w}:{h}", "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True).stdout
    F = np.frombuffer(raw, np.uint8).reshape(-1, h, w).astype(np.float32)
    tw, th = int(bw * w), int(bh * h); x, y = int(bx * w), int(by * h)
    norm = lambda z: (z - z.mean()) / (z.std() + 1e-3)
    T = norm(F[0][y:y+th, x:x+tw]); R = 14; pos = []; lost = 0
    for f in F:
        best = (-2, x, y)
        for yy in range(max(0, y - R), min(h - th, y + R) + 1):
            for xx in range(max(0, x - R), min(w - tw, x + R) + 1):
                c = float((norm(f[yy:yy+th, xx:xx+tw]) * T).mean())
                if c > best[0]: best = (c, xx, yy)
        if best[0] > 0.45:
            _, x, y = best; T = 0.92 * T + 0.08 * norm(f[y:y+th, x:x+tw]); pos.append((x, y))
        else: lost += 1; pos.append(None)
    last, sm = None, []
    for q in pos:
        if q is None: sm.append(None); last = None; continue
        last = q if last is None else (0.5 * last[0] + 0.5 * q[0], 0.5 * last[1] + 0.5 * q[1]); sm.append(last)
    rd = subprocess.Popen(["ffmpeg", "-v", "error", "-i", inp, "-vf", f"fps={fps}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    wr = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(fps), "-i", "-", "-i", inp, "-map", "0:v", "-map", "1:a?",
                           "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    col = [int(a.color[k:k+2], 16) for k in (0, 2, 4)]; lw = max(3, W // 200); k = 0
    while True:
        buf = rd.stdout.read(W * H * 3)
        if len(buf) < W * H * 3: break
        im = np.frombuffer(buf, np.uint8).reshape(H, W, 3).copy(); q = sm[k] if k < len(sm) else None; k += 1
        if q:
            x0, y0 = int(q[0] * W / w), int(q[1] * H / h); x1, y1 = x0 + int(bw * W), y0 + int(bh * H)
            im[y0:y0+lw, x0:x1] = col; im[y1-lw:y1, x0:x1] = col; im[y0:y1, x0:x0+lw] = col; im[y0:y1, x1-lw:x1] = col
        wr.stdin.write(im.tobytes())
    wr.stdin.close()
    if wr.wait(): sys.exit("ffmpeg falhou no track")
    print(f"track: alvo perdido em {lost}/{len(pos)} fotogramas")

def matchcut(a_, b_, out, a):
    W, H, D, fps, _ = probe(a_)
    ta, tb = a.a_out, a.b_in
    fc = (f"[0:v]trim=0:{ta},setpts=PTS-STARTPTS,fps={fps},setsar=1[a];"
          f"[1:v]trim=start={tb},setpts=PTS-STARTPTS,scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={fps},setsar=1[b];"
          f"[a][b]concat=n=2:v=1:a=0" + (f",eq=brightness='min(1,0.8*exp(-pow((t-{ta})/0.06,2)))':eval=frame" if a.flash else "") + "[out]")
    encode(["-i", a_, "-i", b_], fc, out, False)

def label_png(text, W, H, out):
    from PIL import Image, ImageDraw, ImageFont
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    try: f = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Bold.ttf", H // 22)
    except Exception: f = ImageFont.load_default()
    w = d.textlength(text, font=f); x, y = (W - w) / 2, H * 0.08; p = H // 70
    d.rounded_rectangle([x - p * 2, y - p, x + w + p * 2, y + H // 22 + p * 1.5], radius=p, fill=(0, 0, 0, 150))
    d.text((x, y), text, font=f, fill=(255, 255, 255, 255)); im.save(out)

def demo(inp, outdir, a):
    os.makedirs(outdir, exist_ok=True)
    W, H, D, fps, _ = probe(inp)
    made = []
    for fx in FX:
        if fx in ("matchcut", "hit", "beats", "track"): continue
        o = os.path.join(outdir, f"{fx}.mp4")
        try:
            build(fx, inp, o, a); made.append((fx, o)); print("ok", fx, flush=True)
        except SystemExit as ex: print("saltou", fx, "-", str(ex)[:200], flush=True)
    # reel com rótulos: 2 s de cada efeito
    parts = []
    for fx, o in made:
        p = o.replace(".mp4", "-lab.mp4")
        lab = o.replace(".mp4", "-lab.png"); label_png(fx.upper(), W, H, lab)
        run(["ffmpeg", "-v", "error", "-y", "-i", o, "-i", lab, "-t", str(min(2.5, D)), "-filter_complex",
             f"[0:v]scale={W}:{H}[v];[v][1:v]overlay=0:0", "-an", "-c:v", "libx264", "-crf", "20", "-pix_fmt", "yuv420p", "-r", str(fps), p])
        os.remove(lab)
        parts.append(p)
    lst = os.path.join(outdir, "lista.txt"); open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", os.path.join(outdir, "DEMO-todos-os-efeitos.mp4")])
    for p in parts: os.remove(p)
    os.remove(lst)


# ---------- beats + hit (efeito "X-ray hit" com caixas de tracking) ----------
def beats(audio, mx=40):
    """Deteta batidas/ataques numa música (fluxo espectral, só numpy). Devolve [(t, força)] e o BPM estimado."""
    import numpy as np
    sr = 22050
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", audio, "-ac", "1", "-ar", str(sr), "-f", "s16le", "-"], capture_output=True).stdout
    x = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    hop, n = 512, 2048
    fr = np.lib.stride_tricks.sliding_window_view(x, n)[::hop] * np.hanning(n)
    S = np.log1p(np.abs(np.fft.rfft(fr, axis=1)))
    flux = np.maximum(0, np.diff(S, axis=0)).sum(1); flux = (flux - flux.mean()) / (flux.std() + 1e-9)
    ac = np.correlate(flux, flux, "full")[len(flux) - 1:]
    lo, hi = int(60 / 180 * sr / hop), int(60 / 70 * sr / hop)
    bpm = 60 * sr / hop / (lo + int(np.argmax(ac[lo:hi])))
    w = max(1, int(0.12 * sr / hop)); pk = []
    for i in range(w, len(flux) - w):
        if flux[i] == flux[i - w:i + w + 1].max() and flux[i] > 1.2: pk.append((round((i + 1) * hop / sr, 3), round(float(flux[i]), 2)))
    return sorted(pk, key=lambda z: -z[1])[:mx], round(float(bpm), 1)

def boxes_png(img, W, H, out, labels, n=3):
    """Caixas de tracking (cantos + etiqueta) nas zonas com mais detalhe da imagem."""
    from PIL import Image, ImageDraw, ImageFont, ImageFilter
    import numpy as np
    g = np.asarray(Image.open(img).convert("L").resize((W, H)).filter(ImageFilter.FIND_EDGES), np.float32)
    gs = 6; cw, ch = W // gs, H // (gs * 2); cells = []
    for gy in range(1, gs * 2 - 1):
        for gx in range(gs):
            cells.append((g[gy*ch:(gy+1)*ch, gx*cw:(gx+1)*cw].mean(), gx, gy))
    cells.sort(reverse=True); pick = []
    for _, gx, gy in cells:
        if all(abs(gx - a) > 1 or abs(gy - b) > 2 for a, b in pick): pick.append((gx, gy))
        if len(pick) == n: break
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    try: f = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Bold.ttf", max(14, W // 34))
    except Exception: f = ImageFont.load_default()
    col = (120, 230, 255, 255); L = W // 22; lw = max(2, W // 300)
    for k, (gx, gy) in enumerate(pick):
        x0, y0 = gx * cw - cw * 0.3, gy * ch - ch * 0.6; x1, y1 = x0 + cw * 1.6, y0 + ch * 2.2
        x0, y0, x1, y1 = max(8, x0), max(8, y0), min(W - 8, x1), min(H - 8, y1)
        for (ax, ay, dx, dy) in ((x0, y0, 1, 1), (x1, y0, -1, 1), (x0, y1, 1, -1), (x1, y1, -1, -1)):
            d.line([(ax, ay), (ax + dx * L, ay)], fill=col, width=lw); d.line([(ax, ay), (ax, ay + dy * L)], fill=col, width=lw)
        lab = labels[k] if k < len(labels) else f"TRACK {k+1:02d}"
        tw = d.textlength(lab, font=f)
        d.rectangle([x0, y0 - W // 26, x0 + tw + 16, y0 - 2], fill=(10, 30, 40, 200)); d.text((x0 + 8, y0 - W // 26 + 2), lab, font=f, fill=col)
    im.save(out)

def hit(clip, img, out, a):
    W, H, D, fps, au = probe(clip)
    at = [float(x) for x in (a.at or f"{D*0.45:.2f}").split(",")]
    moff = 0.0
    if a.music:   # a batida mais forte da música cai em cima do primeiro hit
        pk, bpm = beats(a.music); drop = max((t for t, _ in pk if t > at[0]), key=lambda t: dict(pk)[t], default=at[0])
        moff = max(0.0, drop - at[0]); print(f"drop da música em {drop}s -> música começa em {moff:.2f}s; BPM≈{bpm}")
    dur = a.hit_len
    tmp = tempfile.mkdtemp(prefix="vfxhit-"); bx = os.path.join(tmp, "boxes.png")
    boxes_png(img, W, H, bx, [s.strip() for s in (a.labels or "").split(",") if s.strip()])
    en = "+".join(f"between(t,{t:.3f},{t+dur:.3f})" for t in at)
    fl = "+".join(f"exp(-pow((t-{t:.3f})/0.05,2))" for t in at)
    ins = ["-i", clip, "-loop", "1", "-t", str(D), "-i", img, "-loop", "1", "-t", str(D), "-i", bx]
    fc = (f"[1:v]scale={int(W*1.06)}:{int(H*1.06)},crop={W}:{H}:x='(iw-{W})/2+6*sin(t*90)':y='(ih-{H})/2+5*cos(t*70)',"
          f"rgbashift=rh=-6:bh=6,fps={fps},format=yuv420p[x];"
          f"[0:v]fps={fps},format=yuv420p[v];[v][x]overlay=0:0:enable='{en}'[h];"
          f"[2:v]format=rgba,fps={fps}[b];[h][b]overlay=0:0:enable='{en}'[h2];"
          f"[h2]eq=brightness='min(1,0.75*({fl}))':eval=frame[out]")
    if a.music:
        ins += ["-ss", f"{moff:.3f}", "-i", a.music]
        cmd = ["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", fc + f";[3:a]afade=t=out:st={D-1}:d=1[m]", "-map", "[out]", "-map", "[m]",
               "-t", str(D), "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out]
        run(cmd)
    else:
        encode(ins, fc, out, au)

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("fx"); ap.add_argument("files", nargs="*")
    ap.add_argument("--at", default=None, help="tempos em segundos, separados por vírgula")
    ap.add_argument("--strength", type=float, default=0.6)
    ap.add_argument("--with", dest="with_", default=None)
    ap.add_argument("--a-out", type=float, default=2.0); ap.add_argument("--b-in", type=float, default=0.0)
    ap.add_argument("--color", default="C9A25A", help="cor RRGGBB (por defeito o dourado da marca)"); ap.add_argument("--box", default=None)
    ap.add_argument("--flash", action="store_true")
    ap.add_argument("--music", default=None); ap.add_argument("--labels", default=None)
    ap.add_argument("--hits", type=int, default=1); ap.add_argument("--hit-len", type=float, default=0.55)
    a = ap.parse_args(); a.color = a.color.lstrip('#')
    if a.fx == "list":
        for k, v in FX.items(): print(f"{k:11} {v}")
    elif a.fx == "matchcut": matchcut(*a.files[:3], a)
    elif a.fx == "beats":
        pk, bpm = beats(a.files[0]); print(json.dumps({"bpm": bpm, "batidas_mais_fortes": sorted(pk[:16])}, ensure_ascii=False))
    elif a.fx == "hit": hit(a.files[0], a.files[1], a.files[2], a)
    elif a.fx == "demo": demo(a.files[0], a.files[1], a)
    else: build(a.fx, a.files[0], a.files[1], a)

if __name__ == "__main__":
    main()
