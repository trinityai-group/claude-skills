# Module: Get started with Microsoft AI models (MAI)

Module `microsoft-ai-models`, 9 units (intro, model overview, chat and reasoning, code generation, speech and transcription, image generation, exercise, assessment, summary). First module of the path "Microsoft AI". MAI = models built by Microsoft AI, distinct from the OpenAI models Azure also sells. The exercise uses the free **MAI Playground** with a personal Microsoft account; Foundry use is in `21-mai-in-foundry.md`, coding use in `22-mai-code.md`.

## Framing

Microsoft AI calls its goal "humanist superintelligence": capable AI that stays controllable, aligned and in service of people. The stated values (care, honesty about limits, reliability, clear experiences, safety and privacy built in, rigorous testing) double as an evaluation checklist: judge a model on control, transparency, reliability and human impact, not only raw capability.

## The family

| Model | Job | Variants and notes |
|---|---|---|
| **MAI-Thinking** | Reasoning and chat: multi step maths and logic, code review, agent planning, enterprise analysis, long multi turn problem solving | Microsoft AI's first reasoning model, built from scratch; mixture of experts, so only part of the weights fire per token (smaller inference footprint than an equal dense model). Wired into Foundry evaluation, tracing, safety, deployment |
| **MAI-Code** | Agentic coding: plan, generate, explain, refactor, multi file features, bug fixes, prototypes from screenshots or designs, run tools and iterate | Lightweight; trained for GitHub Copilot in VS Code and the Copilot CLI. Python, C++, HTML, CSS, .NET, Java, JavaScript, TypeScript |
| **MAI-Voice** | Text (or a short reference clip) to expressive speech; pacing, tone, emotion control; consistent speaker over long content | MAI-Voice = fidelity (audiobooks, courses, podcasts, voice over). **MAI-Voice-Flash** = low latency (call centres, IVR, voice assistants). Both multilingual, emotion control, zero shot voice prompting |
| **MAI-Transcribe** | Speech to text with automatic language detection; robust to accents, noise, poor audio; **contextual biasing** for product names and jargon | Captions, meetings, voicemail, call analytics, domain notes, searchable archives |
| **MAI-Realtime** | Speech to speech in one interface for steerable, low latency voice agents | Pairs MAI audio understanding with MAI voice |
| **MAI-Image** | Photorealistic and design ready generation plus precise edits (recolour, change material, add or remove objects, relocate a scene while keeping layout, render text) | MAI-Image = quality plus controllable editing. **MAI-Image-Flash** = production quality at lower cost |
| MAI-Cyber | Analyse and mitigate security threats | Listed, not covered in depth |
| Microsoft Frontier Tuning | Adapt a foundation model to private data and requirements | Custom option, not covered in depth |

Official names carry a version (for example MAI-Thinking-1, MAI-Code-1.1-Flash); the course drops it. Default to the newest version, and recheck the model card because availability, pricing and benchmarks change.

## Which model for which job

Start from input and output: reason over text = Thinking; code changes = Code; text to audio = Voice; audio to text = Transcribe; live voice chat = Realtime; make or edit images = Image; security analysis = Cyber. Then score the shortlist on accuracy, latency, cost, languages, consistency and safety with your own examples; a Flash variant wins whenever it meets the bar.

## Using each well

- **Thinking**: reserve it for decomposition, calculation, coding, planning or multi constraint comparisons; route extraction, routing and FAQ answers to a faster model. Evaluate with real single and multi turn conversations, define correct, useful, safe and concise up front, test with the production tools and context, measure task completion and error patterns (not fluency), then compare quality, latency, cost. High impact uses still need grounding, safeguards and human oversight.
- **Code**: give requirements, constraints, repo conventions, language and framework versions, expected behaviour; for UI work add the design plus responsive and accessibility needs. Split vague asks into verifiable outcomes. Treat output as a proposal: review correctness, security, accessibility, conventions; run tests, static analysis, security checks; look hard at new dependencies, auth logic, data handling, error paths and infra code; keep human approval for costly or risky changes.
- **Voice**: pick Voice vs Voice-Flash by testing real languages, voices, lengths and response time targets.
- **Transcribe**: test with production like audio (speakers, accents, mics, noise, languages, jargon). Word error rate is not enough; check whether errors change meaning, plus timestamps, speaker separation, formatting and downstream search.
- **Image prompts**: state subject, setting, composition, style, lighting, colour and orientation; for edits say what changes and what must stay. Test hard cases (many objects, exact layout, text, edits, consistency across a set). Review for plausibility, brand accuracy, artifacts and fair representation; hold rights to uploaded images; never use output to mislead.

Sources: https://learn.microsoft.com/en-us/training/paths/microsoft-ai/ · https://learn.microsoft.com/en-us/training/modules/microsoft-ai-models/ (units 01-introduction, 02-model-overview, 03-chat-thinking, 04-code-generation, 05-speech-transcription, 06-image-generation, 07-exercise)
These notes summarize Microsoft Learn content as of December 2026.
