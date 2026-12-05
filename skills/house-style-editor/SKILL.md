---
name: house-style-editor
description: Edits any reel in Rafael's house style in one go — the full pro chain we built for D'Almeida (Nov 2026) as one checklist, from script to finished reel.mp4 + 10 s story. Use for "/house-style-editor", "edita no meu estilo", "edit it in my style", "faz como os da D'Almeida", or whenever a raw clip, photo set or script must become a finished reel for Membrane / D'Almeida / Earth Berry / Trinity. Idea from a "/torsten-roscoe-video-editor — edits it in my style" screenshot (no public code found; this is our own skill).
---

# house-style-editor — "edita no meu estilo"

One skill = Rafael's whole editing standard. Run the steps in order; skip only what the input already has.

## 1. Guião (antes de editar)
- Hook nos primeiros 1,5 s (usar `ig-reel` → `hookscore.py` para pontuar 3 hooks; o score é feito para inglês, em PT usar só como guia).
- Notícia/facto real com fonte + pergunta de debate no fim ("Concordas? Comenta…"). Nada de números inventados.
- Reels longos ~30 s (mín. 10 s), stories ≥ 10 s.
- Texto revisto com `humanizer` / `ig-human` (sem travessões, sem palavras de IA).

## 2. Imagem que mostra o que a voz diz
- Cada frase da voz = uma cena que mostra isso (luz → luz, água → água).
- Fotos boas (Flow Nano Banana / Gemini / ChatGPT do Rafael, 0 créditos) → image-to-video no Flow (Veo, ~12 créditos/clip, já aprovado para conteúdo). Prompt com termos de luz precisos (`ad-director/references/lighting.md`) e "camera only, no text".
- Nunca apresentar imagem de IA como obra real do cliente.

## 3. Montagem
- Fotos → `_gerador/cenas/fotoreel.py`; clips → `_gerador/cenas/cenas.py`; lista/breakdown → `_gerador/breakdown/breakdown.py`.
- Padrão pro: blur-zoom de abertura, palavras reveladas por máscara, cantos de viewfinder, painéis glass, fontes premium alternadas, legendas PT (estilo alterna), transições variadas entre reels (whip, zoom-through, push, light-blur, flash), 2–4 efeitos de `video-fx/references/17-effects.md`.
- **Um só logo no ecrã** (no end card o brasão grande, esconder o do canto). Construção: WhatsApp 917 940 870 no fim; Properties: AMI 27933 pequeno.

## 4. Som
- Voz OmniVoice (clone local, pt-PT). Música licenciada e variada (`~/projects/trinity-dash/assets/music/library`, crédito na legenda se CC-BY). SFX CC0 em cada batida (`assets/sfx`).
- `_gerador/remix_audio.py`: ducking, fades, voz limpa, −14 LUFS / −1,5 dBTP. Correr só depois dos renders acabarem.

## 5. Acabamento invideo (grátis)
- Grade + loudness como em `video-fx` → "Acabamento no invideo". **Sem transições do invideo** (duplicam as nossas e lavam o ecrã).
- Guardar original como `REEL-*-pre-invideo.mp4`.

## 6. Saída e verificação
- `stories.py` + `exportar.py` → `PRONTO-POR-DATA/<data>/<página>/reel.mp4` + `story-10s.mp4`.
- Checar: duração, −14 LUFS, primeiro frame não preto, 3–4 frames ao longo do reel, um só logo, legendas sem erros.
- Legenda do post: `ig-caption` (linha antes do "… mais" forte, uma só pergunta/CTA, 3 hashtags).
- Nada é publicado sem o sim do Rafael.

## Pairs with
`video-fx`, `trinity-motion`, `ad-director`, `humanizer`, `ig-reel`, `ig-caption`, `ig-human`, `dalmeida-post`, `herk-edit-kit`.
