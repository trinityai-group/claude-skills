---
name: video-fx
description: Our own free, local editing-effects pack for reels (ffmpeg only) — Flash Cut, Light Leak, Match Cut, B&W, Film Overlay, Lens Flare, Silhouette, Glow, Distortion/glitch, X-Ray, Closer (punch-in), Exclusion Overlay — plus the viral "X-ray hit" (cut to an AI x-ray of the exact frame on the music drop, with tracking boxes) and beat detection to sync cuts to music. CLI `vfx`. Use when Rafael asks for "effects", "flash cut", "light leak", "x-ray effect", "make it hit on the beat", "sync to the music", or sends an editing-effects reel. For Membrane / D'Almeida / Earth Berry / Trinity reels.
---

# video-fx — efeitos de edição + batida da música ($0, local)

Written by us from a list of effect names (13 effects, from a reel screenshot, 2026-11-16) and from the "X-ray hit" reel (instagram.com/reel/DfDqrsIMTJr — they used Higgsfield, paid; we replaced every paid step). No third-party code.

## CLI
```bash
vfx list                                  # todos os efeitos
vfx <efeito> in.mp4 out.mp4 [--at 1.2,3.4] [--strength 0.6] [--with outro.mp4]
vfx matchcut a.mp4 b.mp4 out.mp4 --a-out 2.5 --b-in 0.8 [--flash]
vfx beats musica.mp3                      # BPM + batidas mais fortes (JSON)
vfx hit clip.mp4 raiox.png out.mp4 [--at 4.0] [--music m.mp3] [--labels "TELHA,RIPA,FUGA DE CALOR"] [--hit-len 0.55]
vfx demo in.mp4 pasta/                    # todos os efeitos + DEMO-todos-os-efeitos.mp4 com rótulos
```
Script: `~/.claude/skills/video-fx/vfx.py` (wrapper `/opt/homebrew/bin/vfx`). Needs ffmpeg + python3 (numpy, Pillow). `silhouette` uses `personfx` (skill person-spotlight).

| Efeito | O que faz |
|---|---|
| flash | clarão branco curto nos cortes (deteta cortes; ou `--at`) |
| lightleak | luz quente a atravessar (screen) |
| matchcut | corta A→B onde as formas coincidem (escolher os tempos à mão) |
| bw | preto e branco contrastado |
| film | grão, vinheta, cintilação, cor de película |
| lensflare | brilho + risco horizontal a passar |
| silhouette | pessoas a negro sobre fundo claro |
| glow | brilho suave nas altas luzes |
| distortion | rajadas de glitch: RGB split + lente + ruído |
| xray | negativo azulado (versão rápida, sem IA) |
| closer | punch-in (zoom rápido) em `--at` |
| exclusion | mistura exclusão com outro clip (`--with`) ou gradiente |
| hit | X-ray hit na batida (ver abaixo) |

## Mais 14 efeitos (25 nov 2026): lowshutter, block, frame, invert, duotone, letterbox, box, track
Cor com `--color`, zona com `--box x,y,w,h`. Lista: `references/14-effects-breakdown.md`.

## Mais 17 efeitos (orbit, frame break, phone mockup, chart grow, vertigo, glass type…)
Lista completa com receita por efeito em `references/17-effects.md` (HyperFrames / trinity-motion / personfx / ffmpeg). Escolher 2–4 por reel e variar.

## X-ray hit (o efeito viral), versão grátis
1. Fotograma exato: `ffmpeg -ss 4.0 -i clip.mp4 -frames:v 1 frame.png`.
2. Raio-X com IA — **Gemini (Nano Banana) ou ChatGPT no Chrome do Rafael** (contas dele, não pagamos extra), prompt: *"Edit this exact frame. Keep the camera, framing and composition identical. Turn it into a realistic X-ray scan: dark blue-black background, glowing cyan-white translucent structure, show what's inside (beams, pipes, insulation, water path). No text, no outlines."* Same size as the frame. (Upload in Gemini asks once to accept its image terms — Rafael accepts, never us.) Fallback sem IA: `vfx xray`/negate do fotograma.
3. `vfx hit clip.mp4 raiox.png out.mp4 --at 4.0 --music musica.mp3 --labels "..."` → corta para o raio-X 0,55 s com tremor, RGB split, caixas de tracking nas zonas com mais detalhe e flash; a música é deslocada para o **drop** (batida mais forte) cair exatamente no hit.
- Brand fits: D'Almeida Construção / Membrane — "o que está por trás da parede/telhado" (canos, humidade, isolamento, membrana). Label AI x-ray as illustration; never present it as a real scan of a client's house.

## Música (faixas) — regras
- Use only tracks with a clear free licence for business use: **Pixabay Music** (Pixabay licence), **YouTube Audio Library** (check "attribution required"), **Free Music Archive** (CC-BY → credit in caption), or Instagram's in-app audio when posting (trending sounds stay in the app). Downloading a track = ask Rafael first. Keep a `CREDITOS` line when CC-BY.
- Never rip music from other reels/Spotify/YouTube videos.
- Sync: `vfx beats` → put cuts/flash/closer on the strong beats; `vfx hit --music` aligns the drop automatically. Voice-over reels: music −16 to −20 dB under voice (mg.py uses volume 0.3).

## Pairs with
`_gerador/mg/mg.py` (motion-graphics reels with voice), `_gerador/breakdown/breakdown.py` (breakdown style), `trinity-motion` (camera moves on a photo), `person-spotlight`, `rea-video` (reverse-engineer a reference), `capcut`.

## Acabamento no invideo (MCP, grátis — exports não gastam créditos)
Feito em 17 nov 2026 nos 28 reels D'Almeida (projeto invideo `dalmeida-reels-novembro-2026-acabamento`, timeline seq-1.1): um único timeline com todos os reels em fila + uma camada de ajuste (adjustment) com grade: curva master em S suave [[0,0],[.25,.22],[.75,.79],[1,1]], vibrance 0.15, sharpness 0.15, temperature 0.04, vignette 0.22 → export por reel com `start/end`, 1080p, `target_lufs -14`, `encode_quality best`.
- ⚠️ NÃO pôr transições do invideo por cima dos cortes onde o reel já tem transições nossas (fotoreel/cenas): duplicam e o ecrã fica branco/lavado. Só grade + loudness.
- Upload: `start_upload` → `curl -X PUT` (script `up.py key=url`), depois `add_media` e `place_media` com `linked_audio`.
- Originais guardados como `REEL-*-pre-invideo.mp4`; depois correr `stories.py` + `exportar.py`.

## Mistura final de som (padrão pro)
`~/Desktop/posts-novembro-2026/_gerador/remix_audio.py`: música com ducking automático (sidechain) sob a voz, entrada/saída suaves, voz com high-pass + compressão, loudness −14 LUFS / −1,5 dBTP. Correr DEPOIS de todos os renders terminarem (nunca enquanto um reel está a ser escrito).
