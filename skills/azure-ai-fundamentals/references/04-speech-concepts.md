# Module: Introduction to AI speech concepts (introduction-ai-speech)

## Why add speech (business framing)
Accessibility (sight or mobility limits), hands-free productivity, more natural experience, many languages and dialects. Start with one high-value speech feature, prove it, then expand. Always keep a text alternative.

## Typical scenarios
- Recognition: live call transcription and routing, call sentiment, meeting notes and captions, clinical dictation, voice commands.
- Synthesis: voice replies from agents and phone bots, reading content aloud, spoken alerts and navigation, narrated e-learning without a studio, voiceovers and game voices.
- Both together: voice customer service, IVR menus, language practice apps, in-car assistants.

## Before you build, check
Audio quality and background noise, language and dialect support, privacy and where audio is stored, latency (live chat needs it fast, batch can wait), accessibility standards such as WCAG.

## Speech to text pipeline (six stages)
1. **Capture**: microphone signal sampled, typically 16 kHz for speech (8 to 16 kHz is the usual band; music uses 44.1 kHz). Basic noise filters.
2. **Pre-processing**: turn the waveform into compact features, most often **MFCCs** (20 to 30 ms overlapping frames, Fourier transform, Mel scale that mimics human hearing, about 13 coefficients per frame).
3. **Acoustic model**: a transformer predicts which **phoneme** (smallest unit of sound; English has about 44) is most likely in each frame, as probabilities. Phonemes are language-specific.
4. **Language model**: resolves sound-alikes ("their" vs "there") from grammar, context and domain vocab; custom models help for medical or legal terms.
5. **Decoding**: beam search keeps the best few candidate sentences while it goes; wider beam = more accurate but slower.
6. **Post-processing**: capitals, punctuation, number formatting, inverse text normalization ("three p m" -> "3 PM"), profanity masking, confidence scores. Azure Speech returns word timestamps and confidence.

## Text to speech pipeline (four stages)
1. **Text normalization**: expand abbreviations, numbers, dates, symbols ("Dr." -> Doctor, "$25.50" -> dollars and cents); resolve words like "read".
2. **Linguistic analysis**: words to phonemes using dictionaries plus grapheme-to-phoneme (G2P) models ("though", "through", "cough").
3. **Prosody**: pitch, duration, loudness, pauses, stress. A transformer predicts them from the whole sentence. Flat prosody is what makes a voice sound robotic.
4. **Synthesis**: acoustic model produces a mel-spectrogram; a **neural vocoder** (WaveNet, WaveGlow, HiFi-GAN) turns it into audio. Usually under a second.

## Knowledge-check facts
- Pre-processing in recognition = extracting feature vectors from the waveform.
- Phonemes = the smallest units of sound in speech.
- Prosody matters because it gives natural pronunciation and rhythm.

Sources: https://learn.microsoft.com/en-us/training/modules/introduction-ai-speech/ (units 1 to 7)
These notes summarize Microsoft Learn content as of December 2026.
