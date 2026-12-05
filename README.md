# Claude Code skills — Trinity AI

Skills we wrote and use every day to build websites, AI agents, automations, videos and marketing for our own companies. Each folder is a Claude Code skill (`SKILL.md` + references/scripts). Copy one into `~/.claude/skills/` to use it.

Only skills we wrote ourselves are here. Client data, keys and internal details were removed.

| Skill | What it does |
|---|---|
| [`ad-angles`](skills/ad-angles) | The 4 jobs an ad or creative can do — 1 Isca de atenção (attention hook), 2 Credibilidade e prova social (credibility + social proof), 3 Urgência |
| [`ai-solution-architect`](skills/ai-solution-architect) | Playbook for the AI solution architect role, based on the Microsoft Learn path Architect AI solutions for business productivity (11 modules) and rewri |
| [`app-security-checks`](skills/app-security-checks) | The 18 security checks (plus 20 deeper pen-test-level defensive checks, 19–38 — JWT, RLS views, request smuggling, cache poisoning, token randomne |
| [`azure-ai-fundamentals`](skills/azure-ai-fundamentals) | Plain-language AI playbook based on the Microsoft Learn AI-900 (Azure AI Fundamentals) paths Introduction to AI concepts and Get started with AI apps  |
| [`brand-story-content`](skills/brand-story-content) | Turn each brand's REAL story into content — in the age of AI anyone can copy your tips, prices and offer; nobody can copy your story. Story bank per |
| [`caption-reel-style`](skills/caption-reel-style) | Guideline for talking-head reels where the captions ARE the edit — a big word behind the speaker's head, small word-by-word captions in front, words |
| [`content-psychology`](skills/content-psychology) | The guideline for EVERYTHING visual we make — reels, videos, photos, carousels, stories, covers, motion graphics, ads — for D'Almeida, Membrane, E |
| [`copilot-studio-agents`](skills/copilot-studio-agents) | Practical playbook for Microsoft Copilot Studio agents, summarised from Microsoft Learn (PL-7008 and related paths, Dec 2026). Use when building, revi |
| [`finance-theory-mit`](skills/finance-theory-mit) | Finance theory playbook, our own summary built on the structure of three free MIT OpenCourseWare courses (15.401 Finance Theory I by Andrew Lo, 15.433 |
| [`foundry-agents-mcp`](skills/foundry-agents-mcp) | Playbook for building agents on Microsoft Foundry (formerly Azure AI Foundry) with Python, based on Microsoft Learn. Use for the Foundry model catalog |
| [`github-copilot-dev`](skills/github-copilot-dev) | Playbook for working with GitHub Copilot in VS Code, based on the Microsoft Learn path Get started with AI-assisted development (AZ-2007) and its Appl |
| [`glass-dock-sidebar`](skills/glass-dock-sidebar) | Pattern reference for a frosted-glass vertical sidebar / dock (slim icon rail floating over a soft background, avatar with online dot on top, sliding  |
| [`growth-funnel`](skills/growth-funnel) | How content turns into clients — awareness levels (Schwartz), the organic → warm ads → cold ads path, the key video and the nurture/framing wind |
| [`house-style-editor`](skills/house-style-editor) | Edits any reel in Rafael's house style in one go — the full pro chain we built for D'Almeida (Nov 2026) as one checklist, from script to finished re |
| [`local-video-mac`](skills/local-video-mac) | Make real AI video (people move, flames flicker, camera flies) LOCALLY on Rafael's Mac for $0 — Phosphene (mrbizarro/Phosphene, MIT Mac app) running |
| [`multi-agent-production`](skills/multi-agent-production) | Production playbook for multi-agent AI systems, distilled from four Microsoft Learn paths (architect, build production-grade capabilities, deploy and  |
| [`person-spotlight`](skills/person-spotlight) | Person Spotlight — our own free, local video effect for real clips - finds the people in every frame and keeps them in colour while the rest goes bl |
| [`probability-for-decisions`](skills/probability-for-decisions) | Probability and statistics for business decisions, our own summary built on the lesson plans of two HarvardX courses on edX, Data Analysis Basic Proba |
| [`roof-report-engine`](skills/roof-report-engine) | Reverse-engineered feature map of the roof-measuring tools sold in NZ (Nearmap, EagleView, Roofr, RoofSnap, RooferPro, iRoofing, Roofgraf, RoofScope)  |
| [`trinity-motion`](skills/trinity-motion) | Trinity Motion — our own free, local rebuild of what Higgsfield sells (camera-motion presets on one photo, VFX presets, brand presets, batch reels), |
| [`untangle-codebase`](skills/untangle-codebase) | Organize a messy codebase safely. Maps the project, finds the tangles (import cycles, giant files, dead files and exports, duplicated code, stray junk |
| [`video-fx`](skills/video-fx) | Our own free, local editing-effects pack for reels (ffmpeg only) — Flash Cut, Light Leak, Match Cut, B&W, Film Overlay, Lens Flare, Silhouette, Glow |
| [`video-playbook`](skills/video-playbook) | Rafael's base for every reel/short/ad (D'Almeida, Membrane, Earth Berry, Trinity) — scroll-stopping hooks, the 11 laws of attention, 39 video format |
| [`visual-style-builder`](skills/visual-style-builder) | Drop in a reference reel or video and get its visual style as a style card - pace (cuts per minute, shot length), layout, framing, text colour and typ |
| [`vsl`](skills/vsl) | Build a complete Video Sales Letter (VSL) — a direct-response sales video script — for any Trinity company or offer, fast. Trigger when the user s |
| [`web-taste-references`](skills/web-taste-references) | Curated award-level websites to study before designing or redesigning a site, landing page or app screen, with the specific pattern each one teaches a |

See [STUDY.md](STUDY.md) for the courses behind the course-based skills, and [viral-studio](https://github.com/trinityai-group/viral-studio) for a full tool we built.

## Install

```bash
git clone https://github.com/trinityai-group/claude-skills.git
cp -R claude-skills/skills/<skill-name> ~/.claude/skills/
```

## Licence

MIT. Course-based skills (Microsoft Learn, MIT OCW, HarvardX) are our own summaries; no course text is copied.
