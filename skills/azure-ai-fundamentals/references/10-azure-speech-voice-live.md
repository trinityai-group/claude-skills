# Module: Get started with speech in Microsoft Foundry (get-started-speech-azure)

## Azure Speech in Foundry Tools
Speech to text, text to speech, speech translation; prebuilt and custom models, speaker identification, custom voices. Try it in the new Foundry portal: Build > Models > AI services tab > "Azure Speech - Speech to Text" or "Text to Speech" playgrounds (upload or record audio; pick a voice, speed, pitch).

## Speech to text (STT)
- Under the hood: acoustic model (audio -> phonemes) + language model (phonemes -> words).
- SDK: `pip install azure-cognitiveservices-speech`. `SpeechConfig(subscription=key, endpoint=...)` + `AudioConfig` (microphone or file) + `SpeechRecognizer`. Events: `recognizing` (partial text) and `recognized` (final); `start_continuous_recognition()`.
- The SDK handles networking, auth, streaming and parsing; use it in a client app or a backend service.
- **Real-time** transcription: stream mic or file audio, get text as it goes (captions, demos).
- **Batch** transcription: point at stored files (SAS URI), get results asynchronously. Jobs are best-effort, usually start within minutes, no guaranteed start time.

## Text to speech (TTS)
- Needs the text and a voice. Neural voices fix flat intonation; custom voices possible. Output to speaker or file.
- SDK: same package; `SpeechSynthesizer`, set `speech_synthesis_voice_name` (for example a multilingual HD neural voice), `speak_text_async(text).get()`, check the result reason for errors.

## Speech to speech and Voice Live
- Pipeline: STT > reasoning (agent or app logic, translation, summary) > TTS.
- Uses: voice assistants, speech translation, hands-free kiosks and tools, accessibility, phone support bots.
- **Voice Live API**: one fully managed service that combines recognition, a generative model and synthesis for low-latency, natural conversations; can also return avatars and trigger actions. You pick the generative model; options include proactive engagement (agent speaks first).
- **Voice mode** on a Foundry agent bakes Voice Live into the agent definition, so the client code stays small.
- SDK: `pip install azure-ai-voicelive` (plus pyaudio, python-dotenv, azure-identity). The playground gives sample code that opens a real-time session, streams mic audio, plays responses and handles interruptions.

## Knowledge-check facts
- Use the STT SDK (not just the playground) to put recognition inside your own application code.
- The TTS SDK handles authentication, network communication and audio generation.
- azure-ai-voicelive opens a real-time connection, streams audio, and handles spoken replies and interruptions.

Sources: https://learn.microsoft.com/en-us/training/modules/get-started-speech-azure/ (units 1 to 7)
These notes summarize Microsoft Learn content as of December 2026.
