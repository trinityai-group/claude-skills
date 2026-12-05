# 17 efeitos "que o Claude consegue criar" — como fazemos cada um ($0)

Fonte: lista num reel (screenshot do Rafael, 17 nov 2026, "17 video effects claude can create"). Só os nomes vieram da imagem; as receitas abaixo são nossas. Ferramentas: **HyperFrames** (`~/projects/trinity-dash/hyperframes`, HTML/GSAP → MP4), **ffmpeg** (`vfx`), **Blender** (trinity-motion), **personfx** (máscara de pessoa), `_gerador/cenas/fotoreel.py` / `cenas.py`.

| # | Efeito | O que é | Como fazemos | Ferramenta |
|---|---|---|---|---|
| 01 | orbit | câmara a rodar à volta do sujeito | foto → profundidade (Depth Anything V2) → orbit L/R; em vídeo real, clip Flow com "slow orbit" | trinity-motion `orbit` |
| 02 | couch wall | parede de vários clips/fotos em grelha atrás/à volta da pessoa | grelha CSS 3×4 de clips com leve parallax; pessoa recortada por cima | HyperFrames + personfx mask |
| 03 | ui world | a pessoa "dentro" de uma interface (cartões, janelas a flutuar em 3D) | cartões glass em `perspective` 3D a orbitar, vídeo atrás | HyperFrames (CSS 3D) |
| 04 | frame break | o sujeito sai fora da moldura (moldura atrás, pessoa à frente) | moldura/cartão desenhado entre o fundo e a pessoa recortada | personfx `--fx mask` + HyperFrames |
| 05 | digital zoom | zoom rápido em degraus para um detalhe (com "pixel" / foco) | `vfx closer --at` + scale em 2–3 degraus + leve blur de movimento | vfx / ffmpeg zoompan |
| 06 | phone mockup | o clip a tocar dentro de um ecrã de telemóvel que entra em cena | moldura de iPhone em SVG, vídeo dentro, entrada com spring | HyperFrames |
| 07 | checklist | lista que se vai marcando ✓ ao ritmo da voz | itens com stagger + check animado + pop SFX | breakdown.py / HyperFrames |
| 08 | headline wall | parede de manchetes de notícias a encher o ecrã | cartões de manchete (texto nosso, fonte citada) a cair/empilhar, zoom para uma | HyperFrames |
| 09 | zoom-through cut | zoom para dentro de um objeto que vira a cena seguinte | já existe: transição `zoom-through` | fotoreel.py / cenas.py |
| 10 | chart grow | gráfico de barras/linha a crescer com o número | SVG animado com dados REAIS citados (nunca inventar) | HyperFrames (+ skill dataviz) |
| 11 | pull-back reveal | começa num detalhe e afasta até revelar o todo | dolly out / crane up numa foto; em vídeo, scale 2.2→1 com ease | trinity-motion `dolly_out` |
| 12 | green screen | pessoa recortada sobre outro fundo | personfx máscara → overlay sobre fundo novo (sem chroma real) | personfx + ffmpeg |
| 13 | paper cut | camadas recortadas em papel, stop-motion | skill `paper-cut-motion` | paper-cut-motion |
| 14 | doodle boil | rabiscos à mão que "fervem" (linhas a tremer) em volta do sujeito | SVG com `feTurbulence` trocado a cada 3 frames (boil 8 fps) | HyperFrames (SVG filter) |
| 15 | vertigo | dolly zoom (fundo estica, sujeito fica) | trinity-motion `dolly_zoom` | trinity-motion |
| 16 | cover story | o vídeo vira capa de revista (título, cabeçalho, barcode) | moldura de revista nossa (sem marca real de revista) sobre frame congelado | HyperFrames |
| 17 | glass type | texto em vidro fosco/refrativo por cima do vídeo | painel `backdrop-filter: blur` + texto com gradiente/brilho | HyperFrames (já nos fotoreel) |

## Regras
- Escolher 2–4 efeitos por reel, não todos; variar entre reels (como as transições).
- Texto sempre feito por nós (nunca pedido ao Flow/IA de vídeo).
- `chart grow`, `headline wall`, `checklist`: só dados e manchetes reais com fonte — nada inventado.
- `cover story`: nunca imitar uma revista real (nome/logotipo).
- `green screen` / `frame break` / `couch wall` com pessoas reais: só filmagem nossa ou com autorização; não trocar pessoas.
- Mapeamento rápido por marca: Construção → checklist, pull-back reveal, zoom-through, digital zoom; Properties → chart grow, headline wall, phone mockup, glass type; Membrane → vertigo, orbit, frame break.
