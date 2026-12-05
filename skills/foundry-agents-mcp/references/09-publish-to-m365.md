# Module: Integrate a Foundry agent with Microsoft 365 (Teams, Copilot, Work IQ)

Module `integrate-foundry-agent-with-m365`, 9 units (intro, publishing options, publish from the portal, Agents Toolkit advanced, Work IQ, test and iterate, exercise, knowledge check, summary). Scenario: a policy Q and A agent works in the playground, but staff live in Teams and want it there or inside Microsoft 365 Copilot.

## What publishing does

Publishing turns a dev asset into an **Agent Application** resource with:
- a **dedicated, stable invocation URL** (new versions are routed behind it, URL never changes),
- its **own Microsoft Entra agent identity**, separate from the project,
- **per user data isolation** (one user's inputs are not visible to others).

Publishing to Microsoft 365 additionally:
- creates an **Azure Bot Service** resource that relays messages between Microsoft 365 and the agent,
- registers a Microsoft Entra ID app for auth,
- builds a **Microsoft 365 publishing package** (a .zip),
- makes the agent discoverable in the Teams agent store.

Other channels: web app preview (demos), stable REST endpoint (embed in your own app), Azure Bot Service channels such as Slack, Telegram, Twilio SMS, Facebook.

## Two routes

| | Direct Foundry publishing | Microsoft 365 Agents Toolkit proxy |
|---|---|---|
| Setup | Minutes | Hours to days |
| Code | None | A proxy app |
| Customisation | Limited | Extensive |
| Debugging | Foundry portal | Full IDE |
| Fits | Standard deployments | Custom SSO, middleware (logging, transforms), dev/staging/prod environments, CI/CD with GitHub Actions or Azure DevOps |

Toolkit flow: Teams or Copilot > Bot Service > **proxy app** (your middleware) > Foundry agent > back. In VS Code or Visual Studio: install the toolkit, Create a New Agent/App > **Custom Engine Agent**, point it at the Foundry agent endpoint with the agent's credentials, test in the **Microsoft 365 Agents Playground** (local Teams simulator), then provision, deploy and register. Use it only when you have a concrete need it solves.

## Publish scopes

| Scope | Where it shows | Approval | Use |
|---|---|---|---|
| **Shared** | "Your agents" in Teams, immediately | None | Personal testing, small pilots |
| **Organization** | "Built by your org" for the whole tenant | Admin approval required | Production |

Admin approval: Microsoft 365 admin center > Agents > All > Requested > **Approve request and activate**. App policies still control who can use it.

## Prerequisites

- Role to publish: **Azure AI Project Manager** on the Foundry project. Role to invoke or chat with the published agent: **Azure AI User** on the agent application scope. (The Work IQ unit names the same roles Foundry Project Manager and Foundry User.)
- Rights to create Azure resources and to register Entra apps.
- **Microsoft.BotService** resource provider registered in the subscription.
- A Microsoft 365 tenant that allows custom apps and bots.
- A Microsoft Agent 365 licence for agent security features (discovery, posture management, Defender threat detection).
- Metadata ready: display name, short description, PNG icons 32x32 and 192x192, publisher name and contact, privacy policy URL, terms of use URL. Never put secrets in metadata; users can see it.

## Portal steps

1. Test well in the playground first.
2. Open the agent > **Publish** > **Teams & Microsoft 365 Copilot**.
3. App ID and tenant ID are generated (note them for troubleshooting). In the Bot Service dropdown choose **Create an Azure Bot Service**.
4. Fill metadata. 5. Pick the scope.
6. **Prepare Agent** (about 1 to 2 minutes), then optionally **Download the package**.
7. Local test: Teams > Apps > Manage your apps > Upload an app > Upload a custom app > the .zip. Check it answers, answers well, is fast enough, tools work.

## Identity and permissions (the classic trap)

The published agent gets a **new identity**. Development permissions on the project identity do **not** carry over. Find the agent application identity in Foundry, then in Azure assign RBAC roles on every resource its tools use (AI Search, storage, Cosmos DB). Symptom if skipped: tools work in Foundry, fail in Teams.

Updating: change, test, republish to make a new package; shared scope means re upload to Teams; organization scope may need re approval per tenant policy.

## Work IQ

- Workplace intelligence layer that keeps a permission aware semantic understanding across Microsoft 365 (and external systems). Exposed as a **CLI and MCP server**; the Foundry agent calls it as a tool instead of you writing mail, calendar and file search code.
- Data: emails, meetings (calendar, notes, decisions), documents (SharePoint, OneDrive), Teams messages, people (who works on what).
- Flow: agent sends the task to Work IQ, Work IQ finds and summarises within the user's permissions, agent answers with that summary.
- Setup (skip to step 3 if an approved connection exists):
  1. Entra: admin provisions the Work IQ service principal and a single tenant app registration; API permission **delegated `WorkIQAgent.Ask`** with admin consent; create a client secret.
  2. Foundry: Tools > Connect a Tool > Catalog > **Work IQ MCP**; enter client ID, secret, tenant authorization, token and refresh URLs; save; copy the OAuth **redirect URL** Foundry shows and add it in the app registration under Authentication as a **Web redirect URI**.
  3. Attach the Work IQ MCP tool to the agent and add instructions on when to use workplace context and what to do if nothing is found.
- Rules: Foundry Project Manager to create connections; developer, runtime identity and OAuth users need Foundry User. Work IQ acts **on behalf of the signed in user**; admin consent does not widen that user's access; **app only auth is not supported**. Enable **Copilot Credits** for billing. Store and rotate secrets outside instructions and code. Connection values cannot be edited after creation, so check before saving.
- Validate: ask about a meeting or document you can see, confirm the tool call really happened, retry with a user who lacks access and confirm data stays hidden. If calls fail, check sign in, redirect URI, admin consent, roles and billing before touching instructions.
- Compliance note: Work IQ honours Microsoft 365 permissions, but processing may happen outside the Azure compliance boundary, and Foundry may store responses depending on configuration. Review terms and regional rules.

## Testing and troubleshooting after publishing

The playground does not reproduce Teams: also check rendering, auth flows, production latency, identity permissions, several users and Teams desktop, web and mobile.

| Symptom | Check |
|---|---|
| No reply in Teams | Bot Service exists and is healthy, its logs, the package was uploaded and agent is published |
| Tools fine in Foundry, broken in Teams | RBAC for the published agent identity |
| Users cannot find it | Scope, pending admin approval, tenant custom app policy; share the direct link for shared scope |
| Slow | Simplify instructions, optimise tools, test other networks |

Monitor Foundry metrics (volume, latency, errors, tool calls) and Application Insights (per conversation traces, error patterns, end to end latency, alerts). Collect feedback through a Teams channel or mailbox. Keep a release test checklist.

## Knowledge check facts

- Publishing to Teams auto creates an **Azure Bot Service** resource.
- Shared versus organization: organization needs **admin approval** before everyone in the tenant gets it.
- After publishing, the agent has a **new identity** and tool permissions must be reassigned.
- Work IQ is a **CLI and MCP server that connects agents to Microsoft 365 data**.
- Use the Agents Toolkit when you need **custom SSO, middleware or multi environment deployment**.

Sources: https://learn.microsoft.com/en-us/training/modules/integrate-foundry-agent-with-m365/ (units 1 to 9)
These notes summarize Microsoft Learn content as of December 2026.
