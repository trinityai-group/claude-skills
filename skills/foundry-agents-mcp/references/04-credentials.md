# Applied Skills credentials covered by this skill

All four are hands-on lab assessments (no multiple choice). The lab takes a few minutes to load, and after launching you must wait 72 hours before launching it again. Mouse and typing are recorded. The duration field was blank on all four pages when read. Each page links a study guide (aka.ms links below).

| Credential | Level | Lab evaluates | Prep training | Study guide |
|---|---|---|---|---|
| Get started developing agents in Microsoft Foundry | Beginner (AI Engineer, Student) | Deploy a model; create an agent; test the agent | get-started-with-generative-ai-and-agents | https://aka.ms/APL0302-StudyGuide |
| Integrate model context protocol tools with agents in Microsoft Foundry | Intermediate (AI Engineer, Developer, Student) | Select and deploy a model; create and configure an agent; connect the agent to an MCP server with an MCP tool; monitor agent and MCP tool usage | connect-agent-to-mcp-tools | https://aka.ms/APL3034-StudyGuide |
| Develop an agent with integrated tools | Intermediate (AI Engineer, Developer) | Create and configure agents with the Foundry SDK; configure a built-in agent toolset; create a custom tool | get-started-with-generative-ai-and-agents | https://aka.ms/APL3032-StudyGuide |
| Develop a generative AI chat app using the Microsoft Foundry SDK | Intermediate (AI Engineer, Developer) | Prepare and deploy a model; create a chat app with the SDK; implement chat history | path apl-3030 / module ai-foundry-sdk | https://aka.ms/APL3030-StudyGuide |

Expected background: comfort with the new Foundry portal and generative AI concepts; the chat app credential requires real Python or C# coding (non-coders are pointed to "Create an AI agent" instead).

## Prep checklist

- [ ] Create a project, deploy a model from the catalog, pick type, version and TPM, and know what to do when quota or region blocks it.
- [ ] Set instructions, temperature and max tokens in the playground; reset with New chat.
- [ ] Save a playground config as an agent; read its YAML; add Web search or Code Interpreter; publish or preview it.
- [ ] Create an agent in code with `agents.create_version` and `PromptAgentDefinition`; call it with a conversation and `agent_reference`; delete the version.
- [ ] Add a custom function tool: declare `FunctionTool`, handle `function_call` items, return `function_call_output` with the matching `call_id`.
- [ ] Attach an `MCPTool` (label, url, allowed tools, approval mode) and complete the approval loop.
- [ ] Check the agent Monitor and Cost tabs (token usage, tool calls) for the MCP monitoring task.
- [ ] Build a chat loop with the SDK and keep history (`previous_response_id` or conversation, or a growing messages list).
- [ ] Use `DefaultAzureCredential` and `az login`; know which endpoint each client needs.

## Knowledge-check facts

- Lab-based, 72 hour wait between lab launches.
- MCP credential adds a monitoring task that the training module only touches lightly; practise reading Monitor and Cost tabs.
- "Integrated tools" credential means built-in tools plus a custom tool, done through the SDK.

Sources: https://learn.microsoft.com/en-us/credentials/applied-skills/get-started-developing-agents-in-microsoft-foundry/ · https://learn.microsoft.com/en-us/credentials/applied-skills/integrate-model-context-protocol-tools-with-agents-in-microsoft-foundry/ · https://learn.microsoft.com/en-us/credentials/applied-skills/develop-an-agent-with-integrated-tools/ · https://learn.microsoft.com/en-us/credentials/applied-skills/build-a-generative-ai-chat-app/
These notes summarize Microsoft Learn content as of December 2026.
