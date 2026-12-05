# Module: Plan and prepare to develop AI solutions on Azure

Module `prepare-azure-ai-development`, 9 units (intro, what is AI, Foundry Tools, Microsoft Foundry, developer tools and SDKs, responsible AI, exercise, assessment, summary). First module of the path "Develop generative AI apps in Azure". It is a planning map: which AI capability you need, which Azure service gives it, which tools you code with, and which principles you design against.

## Pick the capability first

Five capability groups a developer can plug into an app:

| Capability | What it gives you |
|---|---|
| Generative AI and agents | LLMs that write original answers; agents add instructions plus tools to act on tasks |
| Natural language processing | Older statistical and task specific text analysis (classification, sentiment, summaries). Still useful where an LLM is overkill |
| Speech | Speech to text and text to speech, now robust to noise, interruptions and accents |
| Computer vision | Read images, video and camera feeds; multimodal LLMs can also produce images and video |
| Information extraction | Mix of the above to pull fields out of forms, receipts, recordings |

Naming the capability first tells you which service to provision.

## Foundry Tools (prebuilt APIs)

Not every job needs an LLM. Foundry Tools are ready made APIs hosted in the Foundry resource; often cheaper and more predictable than an agent:

- **Azure Language**: entities, sentiment, summarisation, conversational language understanding, question answering.
- **Azure Speech**: speech to text, text to speech, real time voice.
- **Azure Translator**: text translation across many languages.
- **Azure Document Intelligence**: prebuilt or custom extraction from invoices, receipts, forms.
- **Azure Content Understanding**: multimodal extraction from documents, images, video and audio.

Call them through their own endpoint with a key or Entra token, via their SDK or REST. Old names you will still see in SDKs: Azure AI Services, earlier Cognitive Services. For new work, use the tools inside a Foundry resource rather than standalone resources.

## Foundry resource and projects

- A **Foundry resource** (Azure) supplies compute, storage, tools. It can host several **projects**, one marked default.
- A project groups: model deployments (reached via the project endpoint with Foundry SDKs or the Azure OpenAI endpoint with OpenAI SDKs), agents (Agent Service on the project endpoint), tools (built in, MCP, Foundry Tools), and knowledge (Foundry IQ as one MCP based knowledge connection).
- The portal is where most projects start: compare and deploy models, build agents, add MCP and knowledge connections, try Foundry Tools, manage access, copy endpoints and keys. The SDK automates the same things in scripts and CI/CD.
- Older "classic" projects used a hub architecture; the new portal does not yet cover every classic task.

## Developer tooling

- IDE choice: Visual Studio for .NET heavy Windows work, VS Code for polyglot and open source stacks. Both fine.
- **Foundry Toolkit for VS Code**: browse project resources, deploy from the catalog, playgrounds, visual and YAML agent designer, generate integration code.
- GitHub for source control and DevOps; GitHub Copilot inside both editors.
- SDKs to plan for: the Foundry SDK (projects, agents, Foundry IQ), the OpenAI API and SDKs (chat against Foundry models that speak OpenAI syntax), and per tool Foundry Tools SDKs or REST.

## Responsible AI principles (Microsoft's six)

| Principle | Practical meaning for a developer |
|---|---|
| Fairness | No biased outcomes across groups; check training data and per group performance from day one |
| Reliability and safety | Rigorous testing and release control; thresholds on confidence scores |
| Privacy and security | Protect personal data in training and at inference time |
| Inclusiveness | Benefit everyone; involve diverse people in design and testing |
| Transparency | Users know the purpose, how it works, limits, confidence and how their data is used |
| Accountability | Humans own the system; work inside a governance framework |

The deeper four stage process (map, measure, mitigate, manage) is in `19-responsible-generative-ai.md`.

Sources: https://learn.microsoft.com/en-us/training/paths/develop-generative-ai-apps/ · https://learn.microsoft.com/en-us/training/modules/prepare-azure-ai-development/ (units 1-introduction, 2-what-is-ai, 3-azure-ai-services, 4-azure-ai-foundry, 5-tools-and-sdks, 6-responsible-ai, 7-exercise-explore-ai-foundry)
These notes summarize Microsoft Learn content as of December 2026.
