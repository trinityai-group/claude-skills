# Module: Get started with voice agents in Microsoft Foundry (get-started-foundry-voice-agents)

## What a voice agent is
Foundry Agent Service agent with Interaction mode = Voice. Three capabilities: **listening** (audio in, detect when the caller finished), **reasoning** (model + instructions + tools), **speaking** (reply in the chosen voice). Foundry runs the voice orchestration. A **native speech-to-speech model** processes audio directly; a **text-based model** chains recognition > text reply > synthesis. Start with the managed model and a compatible voice the portal offers.

## Start small
Example: a returns assistant that explains a sample returns policy and asks clarifying questions; no order system, no phone line. Keep **answering** separate from **acting**: checking an order or issuing a refund needs tools, permissions and confirmation. You cannot switch an existing agent from text to voice; availability depends on project, subscription and region.

## Configure
- Create: name, Interaction mode Voice, a goal (for example, help callers understand the returns policy).
- Default instructions come in five sections: **Personality**, **Environment** (spoken setting, language, details to confirm such as names and reference numbers), **Tone** (short replies, plain words, one question at a time, stop when interrupted), **Goal** (flow from greeting to answer to next step), **Guardrails** (no invented facts, confirm key details, resist rule changes, hand off to a person, no claiming actions without tools, do not ask for unnecessary sensitive data).
- **Voice**: preview, choose one that speaks the language clearly and pronounces key terms; playback speed matters. Voices and advanced options depend on the model.
- **Greeting**: optional static opening that names the assistant and invites the request.
- Length of answers is fixed in instructions, not by changing the voice. For real services, add knowledge bases and tools instead of stuffing facts in the prompt.

## Test and tune
- Test with real audio, not just typing: known-answer questions, ambiguous requests, out-of-scope questions, mid-sentence pauses, interruptions and corrections, tool success, failure and empty results.
- **Turn detection** (Advanced settings): **Azure semantic** uses meaning; **Basic** uses volume and silence. Longer silence duration = fewer cut-offs but slower replies; shorter = faster but may cut the caller off.
- **Interim response** ("One moment while I check") covers tool delays; it signals work in progress, not success.
- Use transcripts and Traces; with native speech-to-speech the transcript is a side output, so also listen.
- Symptom to fix: long answers > instructions; premature replies or long waits > turn detection; hard to understand > voice and playback; unexplained pauses > tool latency and interim responses.
- Change one setting at a time, rerun the same tests; every save creates a new agent version.

## Knowledge-check facts
- Replies during mid-sentence pauses with Basic detection -> increase silence duration.
- Accurate but long answers -> instruct one or two short sentences and one question at a time.
- No tools and asked for a refund -> say it cannot issue refunds and point to the support team.

Sources: https://learn.microsoft.com/en-us/training/modules/get-started-foundry-voice-agents/ (units 1 to 7)
These notes summarize Microsoft Learn content as of December 2026.
