# Module: Get started with Microsoft AI models in Foundry

Module `microsoft-ai-in-foundry`, 9 units (intro, MAI models in Foundry, MAI-Thinking, MAI-Image, MAI-Transcribe, MAI-Voice, exercise, assessment, summary). Same families as `20-mai-models.md`, now seen through the Foundry catalog, model cards and playgrounds. Lab needs an Azure subscription.

## Selection process in Foundry

1. Define the task and measurable acceptance criteria (for example: domain term recognition for transcription, time to first audio for a voice bot, instruction following or cost per accepted image).
2. Shortlist with catalog filters: collection, inference task, capabilities, **lifecycle status**, deployment option and **region** (a model may not offer the deployment type you need in your region).
3. Read the **model card**: capabilities and architecture, intended uses and limits, responsible AI guidance, inputs, outputs, languages, context limits, versions, deployment options, benchmarks (quality, safety, latency, throughput, estimated cost).
4. Test representative and hard cases in the modality's playground, keeping a fixed, repeatable test set so models and versions compare fairly.
5. Weigh quality, safety, latency and cost; pick the model and deployment option.
6. Monitor in production and reevaluate when the model or requirements change.

Benchmarks build a shortlist; your own prompts, audio and images decide. Choosing a fitting model and adding safety, security, privacy and human oversight is your responsibility.

## Where each MAI model lives

| Model | Where to try it | Model card named in the module |
|---|---|---|
| MAI-Thinking | Foundry model playground | MAI-Thinking-1 |
| MAI-Image family | Foundry playground | MAI-Image-2.5-Pro, MAI-Image-2.6, MAI-Image-2.6-Flash |
| MAI-Transcribe | Speech playground; it is a model option of **Azure Speech in Foundry Tools** | MAI-Transcribe-2 |
| MAI-Voice family | Speech playground; supported in **Azure Speech in Foundry Tools** | MAI-Voice-2 |

## MAI-Thinking checks

Do not grade on how convincing it sounds. Check that it reaches a correct, reproducible conclusion; uses supplied evidence without inventing; follows every constraint and output format; admits missing or uncertain information; calls tools correctly. Multi turn: does earlier context help or distract. Agents: measure task completion and tool call accuracy. In production ground it on authoritative data, validate structured output before passing it on, confirm consequential actions, measure end to end latency and cost, and route easy requests to a faster model.

## MAI-Image variants

- MAI-Image: high quality plus precise, controllable editing.
- MAI-Image-Flash: production quality, cheaper.
- **MAI-Image-Pro** (only in this module): object consistency, visual reasoning and world knowledge for demanding creative work.

Edit prompts should list what must stay fixed (shape, label, camera angle, background, lighting) as well as the change. Score with a rubric and several reviewers: prompt adherence, consistency of objects, people, branding and text, edit accuracy and untouched regions, plausibility, artifacts, stereotypes or unsafe content, latency and cost per usable image. Disclose generated content where appropriate.

## MAI-Transcribe specifics

- This module says 40+ languages; the overview module says 50+. Trust the current model card.
- Contextual biasing: give a relevant term list; an unrelated or bloated list can make accuracy worse.
- Test interruptions, overlapping speech, names, numbers, code switching, codecs. Measure meaning changing errors, terminology, language detection, timestamps and speaker info, live latency, and the quality of downstream summaries or search.
- Recordings are sensitive: set retention and access rules, encrypt in transit and at rest, tell people they are recorded, review key transcripts before high impact decisions.

## MAI-Voice specifics

- Neither variant wins by default: Flash is not automatically right for every interactive app, nor full Voice for every recording.
- Listen for pronunciation of names, numbers, abbreviations and jargon; fit of pace, emphasis and emotion; speaker consistency across long passages and sessions; artifacts around punctuation; time to first audio; intelligibility. Use a consistent rubric and diverse listeners; automated metrics cover latency, not naturalness.
- Voice assistant pipeline: MAI-Transcribe (speech in) > chat or reasoning model > MAI-Voice (speech out). Measure from end of user speech to start of reply audio; end of speech detection, streaming, inference, tools and synthesis all add delay. MAI-Realtime collapses this into one speech to speech model.
- Synthetic voices only with consent; tell users the voice is generated; protect reference recordings.

Sources: https://learn.microsoft.com/en-us/training/modules/microsoft-ai-in-foundry/ (units 01-introduction, 02-microsoft-ai-models, 03-mai-thinking, 04-mai-image, 05-mai-transcribe, 06-mai-voice, 07-exercise)
These notes summarize Microsoft Learn content as of December 2026.
