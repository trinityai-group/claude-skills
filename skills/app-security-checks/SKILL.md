---
name: app-security-checks
description: The 18 security checks (plus 20 deeper pen-test-level defensive checks, 19–38 — JWT, RLS views, request smuggling, cache poisoning, token randomness, timing, Unicode, etc.) for every app/site we build or change (Trinity OS, BoneOhio, Membrane, D'Almeida, Earth Berry, Field OS, client sites). Run before any deploy, after any new route/API/DB change, and when the user says "security", "is it safe", "check the app", "before launch". Automated half = global `security-scan` command (also VS Code task "🔒 Security scan"); the other half is a manual review listed here. Read-only by default — fixes that touch prod (DB, keys, DNS) need the user's OK.
---

# 18 security checks (per app)

Automated scan (never prints secret values):
```bash
security-scan                          # the project you're in (global command, any folder)
security-scan --all                    # all our projects + live sites
security-scan --repo ~/projects/<app>  # one project
security-scan --url https://site.com   # probe a live site (.env, .git, stack traces)
```
Supabase projects: `get_advisors(project_id, "security")` — catches RLS off, anon-callable SECURITY DEFINER, leaked-password protection.

| # | Check | Auto? | How to verify / fix |
|---|---|---|---|
| 1 | Exposed DB credentials | ✅ | No `postgres://user:pass@host` in code/CI except localhost test DBs. Use env vars / secrets store. |
| 2 | Public `.env` | ✅ live | `curl https://site/.env` must not return KEY=…; `.env*` in `.gitignore`. |
| 3 | Hardcoded secrets | ✅ | Keys only from `process.env` / `os.environ`. Rotate anything that was ever committed. |
| 4 | Weak auth | manual | Passwords hashed (argon2/bcrypt), rate-limited login, no default/demo creds in prod, session expiry, magic keys long+random. |
| 5 | Missing authz check | manual | Every API handler checks *who* and *what role* server-side — not just "logged in". |
| 6 | Cross-user access | manual | Every query scoped by owner/tenant id (Trinity: `foraDaMuralha()` tenant wall; Supabase: RLS by org). Try another user's id → must 403/404. |
| 7 | Open DB permissions | Supabase advisors | RLS on every table; anon role can't call SECURITY DEFINER funcs; Postgres never exposed publicly (VPS ufw 22/80/443 only). |
| 8 | Cloud service misconfig | manual | Buckets private by default, CORS not `*` on authenticated APIs, Caddy basic_auth on internal tools, no admin panels on public ports. |
| 9 | Unprotected admin route | ✅ hint | `/admin`, `/api/admin`, internal dashboards behind auth (BoneOhio web = 127.0.0.1 only). |
| 10 | Exposed prod debug tools | ✅ | No `debug=True`, no public source maps, no dev servers on public ports. |
| 11 | Logs leak secrets | ✅ hint | Never log tokens/passwords/keys or full request headers; mask (`sk-…ab`). |
| 12 | Verbose prod errors | ✅ live | Client gets a generic message; stack traces only in server logs. |
| 13 | Secrets in git | ✅ | `.env` never tracked; history scanned — a secret in history = rotate it, deleting the line isn't enough. |
| 14 | Secrets in JS | ✅ | Nothing secret in `public/`, `NEXT_PUBLIC_*`, `VITE_*` or built bundles. Only publishable/anon keys client-side. |
| 15 | Client-only security | manual | Validation, prices, roles, limits re-checked on the server; hiding a button is not access control. |
| 16 | Input validation | ✅ hint | Schema-validate every body/query (zod/pydantic), size limits on uploads, reject unknown fields. |
| 17 | SQL injection | ✅ | Parameterised queries only (Prisma tagged `$queryRaw\`\``, `sql\`\``); `*RawUnsafe` never with user input. |
| 18 | NoSQL injection | ✅ | No raw `req.body` into Mongo filters, no `$where`; whitelist fields. |

## Checks 19–38 — pen-test level (added 2026-11-16)
Deeper, defensive checks for **our own apps** — full table with "what goes wrong / how to check / fix" in [references/pen-test-20.md](references/pen-test-20.md). All manual (the scanner does not cover them). Run them before a launch that takes logins or money, and after adding auth, uploads, webhooks, realtime or a new proxy/CDN.

19 HTTP/2 Rapid Reset · 20 long-username / bcrypt truncation · 21 SAML bypass · 22 nOAuth email spoof · 23 GraphQL aliases · 24 2FA / one-time-code replay · 25 ReDoS regex · 26 JWT alg confusion · 27 request smuggling · 28 cache poisoning · 29 spoofed IP header · 30 views bypass RLS · 31 `Math.random` tokens · 32 timing attack · 33 padding oracle · 34 prototype pollution · 35 template injection · 36 XXE file read · 37 WebSocket hijack · 38 Unicode normalisation

Start with 30, 29, 26, 31, 32, 38, 24 (most likely to bite our Supabase + Node + Caddy stack). Never test a site we don't own; nothing that loads or breaks production without Rafael's OK.

## Checks 39–52: business logic, "cheat the app" (added 2026-11-28)
Admin URL, ID swap, key in browser, price change, −1 qty, fake paid Pix/webhook, coupon reuse, premium flag, admin at sign-up, code guessing, prompt injection, XSS, secrets in GitHub, open DB. Table in [references/business-logic-14.md](references/business-logic-14.md). Must pass 42–46 before any app takes real money.

## Workflow
1. Run the scanner → triage each finding by reading the line (false positives are common: CSS tokens, test fixtures, CI localhost DBs, vendored repos).
2. Walk the manual rows (4, 5, 6, 8, 15) for any app that has accounts or tenant data, then checks 19–38 that apply (see the "Applies" column).
3. Fix in code; anything touching prod (DB migrations, key rotation, DNS, firewall) → show the exact change and wait for a yes.
4. Re-run the scanner; record the date + result in the app's vault note.

Related memory: tenant-wall, safe-fail-principle, never-delete-content.
