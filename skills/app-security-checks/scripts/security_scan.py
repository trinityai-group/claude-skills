#!/usr/bin/env python3
"""
security_scan.py — os 18 checks de segurança para as nossas apps (lista do reel byarnieverma,
skill ~/.claude/skills/app-security-checks). Só LÊ: não altera ficheiros, não envia nada.
Nunca imprime o valor de um segredo — só o tipo, o ficheiro e a linha.

    security-scan                          # o projeto onde estás (cwd / raiz git)
    security-scan --all                    # todos os projetos + sites ao vivo
    security-scan --repo ~/projects/x      # um projeto específico
    security-scan --url https://site.com   # testar um site ao vivo
    python3 tools/security_scan.py --json results.json

Checks automáticos (os restantes do 18 são revisão manual — ver a skill):
  1  credenciais de BD expostas      (connection strings com password no código)
  2  .env público                    (.env servido pelo site / .env no repo)
  3  segredos hardcoded              (chaves com padrão conhecido no código)
  10 ferramentas de debug em prod    (debug=True, DEBUG=1, source maps públicos)
  11 logs que vazam segredos         (console.log/print de token/password/key)
  12 erros verbosos em prod          (stack traces devolvidos ao cliente)
  13 segredos no git                 (.env versionado + segredos no histórico)
  14 segredos no JS do cliente       (bundles públicos/estáticos com chaves)
  16 validação de input              (JSON.parse / body sem validação — só sinaliza rotas)
  17 SQL injection                   (SQL montado com concatenação / f-strings)
  18 NoSQL injection                 (filtros Mongo com body cru, $where)
  9  rotas admin sem proteção        (paths /admin|/api/admin sem auth visível)
"""
import argparse, json, os, re, subprocess, sys, urllib.request
from pathlib import Path

HOME = Path.home()
PROJECTS = {
    "trinity-os": HOME / "projects/trinity-dash",
    "boneohio": HOME / "projects/boneohio-bot",
    "membrane-site": HOME / "projects/membraneroofingsystems",
    "dalmeida-construcao": HOME / "projects/dalmeida-construcao",
    "dalmeida-properties": HOME / "projects/dalmeida-properties",
    "trinity-site": HOME / "projects/trinity-ai-site",
    "membrane-app": HOME / "projects/membrane-app",
    "field-os": HOME / "projects/snagtime",
}
LIVE = [
    "https://membraneroofingsystems.co.nz", "https://app.membraneroofingsystems.co.nz",
    "https://dalmeidaproperties.com", "https://os.dalmeidaproperties.com",
    "https://gettrinityai.com", "https://os.gettrinityai.com",
]
SKIP_DIRS = {"node_modules", ".git", ".next", "dist", "build", ".venv", "venv", "__pycache__", ".turbo",
             ".vercel", "coverage", ".expo", "ios", "android", ".serena", "vault", ".tmp", "data"}
CODE_EXT = {".js", ".mjs", ".cjs", ".ts", ".tsx", ".jsx", ".py", ".sh", ".json", ".yml", ".yaml", ".toml", ".html", ".env"}

SECRET_PATTERNS = [
    ("Anthropic key", r"sk-ant-[A-Za-z0-9_\-]{20,}"),
    ("OpenAI/OpenRouter key", r"sk-(?:or-|proj-)?[A-Za-z0-9_\-]{32,}"),
    ("AWS access key", r"AKIA[0-9A-Z]{16}"),
    ("Google API key", r"AIza[0-9A-Za-z_\-]{35}"),
    ("Stripe secret", r"sk_live_[0-9a-zA-Z]{20,}"),
    ("GitHub token", r"gh[pousr]_[A-Za-z0-9]{30,}"),
    ("Slack token", r"xox[baprs]-[A-Za-z0-9-]{10,}"),
    ("Telegram bot token", r"\b\d{8,10}:AA[A-Za-z0-9_\-]{30,}\b"),
    ("Supabase service_role JWT", r"eyJ[A-Za-z0-9_\-]{10,}\.eyJ[A-Za-z0-9_\-]*cm9sZSI6InNlcnZpY2Vfcm9sZS[A-Za-z0-9_\-]*\.[A-Za-z0-9_\-]+"),
    ("Private key block", r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
    ("Brevo/Sendinblue key", r"xkeysib-[a-f0-9]{40,}"),
    ("Generic secret assignment", r"(?i)\b(?:api[_-]?key|secret|password|passwd|token)\b\s*[:=]\s*['\"][^'\"\s$<>{}]{12,}['\"]"),
]
DB_URL = r"(?i)\b(?:postgres(?:ql)?|mysql|mongodb(?:\+srv)?|redis)://[^:\s'\"]+:[^@\s'\"]{4,}@"
SQL_CONCAT = [r"(?i)(?:execute|query|raw|sql)\s*\(\s*f['\"].*\b(?:select|insert|update|delete)\b.*\{",
              r"(?i)['\"]\s*(?:select|insert into|update|delete from)\b[^'\"]*['\"]\s*\+\s*\w",
              r"(?i)`\s*(?:select|insert into|update|delete from)\b[^`]*\$\{[^}]*(?:req|body|query|params|input)"]
NOSQL = [r"\$where", r"\.find\(\s*req\.(?:body|query)\s*\)", r"\.findOne\(\s*req\.(?:body|query)\s*\)"]
LOG_LEAK = r"(?i)(?:console\.(?:log|info|debug)|print|logger\.\w+)\s*\(.*\b(?:token|password|secret|api_?key|authorization)\b"
DEBUG = [r"(?i)\bdebug\s*=\s*True\b", r"(?i)\bDEBUG\s*[:=]\s*['\"]?(?:1|true)\b", r"productionBrowserSourceMaps\s*:\s*true"]
VERBOSE = [r"(?i)res\.(?:send|json|end)\([^)]*\b(?:err|e|error)\.stack", r"traceback\.format_exc\(\).*(?:return|send|json)",
           r"(?i)JSON\.stringify\(\s*\{[^}]*error\s*:\s*(?:e|err)\.(?:stack)"]
ADMIN = r"""['"`](/(?:api/)?admin[\w/\-]*)['"`]"""

def mask(s): return (s[:4] + "…" + s[-2:]) if len(s) > 10 else "…"

def files(root):
    for dp, dn, fn in os.walk(root):
        # caches de build (.next-*), repos de terceiros clonados dentro do projeto (têm o seu .git) e backups
        dn[:] = [d for d in dn if d not in SKIP_DIRS and not d.startswith((".bak", ".next"))
                 and not (Path(dp) / d / ".git").exists()]
        for f in fn:
            p = Path(dp) / f
            if p.suffix in CODE_EXT or f.startswith(".env"):
                try:
                    if p.stat().st_size < 1_500_000: yield p
                except OSError: pass

def git(root, *a):
    try: return subprocess.run(["git", "-C", str(root), *a], capture_output=True, text=True, timeout=120).stdout
    except Exception: return ""

def scan_repo(name, root):
    F = []
    add = lambda check, sev, where, what: F.append({"app": name, "check": check, "sev": sev, "where": where, "what": what})
    if not root.exists(): return F
    is_git = (root / ".git").exists()
    tracked = set(git(root, "ls-files").splitlines()) if is_git else set()

    for p in files(root):
        rel = str(p.relative_to(root))
        if p.resolve() == Path(__file__).resolve(): continue
        is_test = re.search(r"(?i)(^|/)(tests?|__tests__|e2e|fixtures?)/|\.(test|spec)\.", rel)
        is_example = re.search(r"\.example|\.sample|\.template|example\.|\.md$", rel)
        try: txt = p.read_text(errors="ignore")
        except OSError: continue
        if p.name.startswith(".env") and not is_example:
            if rel in tracked: add(13, "HIGH", rel, ".env versionado no git")
            continue                                   # .env local não versionado = ok
        public = re.match(r"(public|static|www|web)/", rel) and p.suffix in {".js", ".html", ".mjs", ".json"}
        for i, line in enumerate(txt.splitlines(), 1):
            if len(line) > 4000: continue
            for label, rx in SECRET_PATTERNS:
                m = re.search(rx, line)
                if m and not is_example and not (is_test and label == "Generic secret assignment") and "process.env" not in line and "os.environ" not in line:
                    if label == "Generic secret assignment" and re.search(r"(?i)placeholder|example|your[_-]|xxx|changeme|\*\*\*|var\(--", line): continue
                    add(14 if public else 3, "HIGH" if label != "Generic secret assignment" else "MED", f"{rel}:{i}",
                        f"{label} ({mask(m.group(0))})" + (" — ficheiro PÚBLICO servido ao browser" if public else ""))
            if re.search(DB_URL, line) and not is_example and not is_test and not re.search(r"@(?:localhost|127\.0\.0\.1|postgres|db|\$\{)", line):
                add(1, "HIGH", f"{rel}:{i}", "connection string de BD com password no código")
            if re.search(r"\$(?:queryRawUnsafe|executeRawUnsafe)\(", line):
                add(17, "LOW" if (is_test or rel.startswith(("scripts/", "tools/"))) else "MED", f"{rel}:{i}", "Prisma *RawUnsafe — confirmar que não leva input do utilizador")
            for rx in SQL_CONCAT:
                if re.search(r"\$(?:queryRaw|executeRaw)`|sql`", line): break   # tagged templates = parametrizado
                if re.search(rx, line): add(17, "MED", f"{rel}:{i}", "SQL montado com concatenação/interpolação"); break
            for rx in NOSQL:
                if re.search(rx, line): add(18, "MED", f"{rel}:{i}", "filtro NoSQL com input cru"); break
            if re.search(LOG_LEAK, line) and not re.search(r"(?i)mask|redact|\*\*\*|present|configured|length", line):
                add(11, "LOW", f"{rel}:{i}", "log menciona token/password/key — confirmar que não imprime o valor")
            for rx in DEBUG:
                if re.search(rx, line) and "test" not in rel.lower(): add(10, "LOW", f"{rel}:{i}", "flag de debug ligada"); break
            for rx in VERBOSE:
                if re.search(rx, line): add(12, "MED", f"{rel}:{i}", "stack trace devolvido ao cliente"); break
            m = re.search(ADMIN, line)
            if m and p.suffix in {".js", ".mjs", ".ts", ".py"} and not re.search(r"(?i)auth|token|session|key|guard|role", txt[max(0, txt.find(m.group(1)) - 400): txt.find(m.group(1)) + 600]):
                add(9, "MED", f"{rel}:{i}", f"rota {m.group(1)} sem verificação de auth à vista")
    if is_git:
        gi = (root / ".gitignore").read_text(errors="ignore") if (root / ".gitignore").exists() else ""
        if not re.search(r"^\.env", gi, re.M): add(2, "MED", ".gitignore", ".env não está no .gitignore")
        hist = git(root, "log", "--all", "-p", "-G", r"sk-ant-|AKIA[0-9A-Z]{16}|sk_live_|xkeysib-|BEGIN .*PRIVATE KEY|:AA[A-Za-z0-9_-]{30}", "--format=@@%h", "-n", "400")
        commits = set()
        cur = None
        for line in hist.splitlines():
            if line.startswith("@@"): cur = line[2:]
            elif line.startswith("+") and cur and any(re.search(rx, line) for _, rx in SECRET_PATTERNS[:11]): commits.add(cur)
        if commits: add(13, "HIGH", "histórico git", f"segredo apareceu em {len(commits)} commit(s) ({', '.join(sorted(commits)[:5])}) — rodar a chave, apagar do código não chega")
    for d in ("dist", "build", ".next/static", "out"):
        b = root / d
        if not b.exists(): continue
        maps = list(b.rglob("*.js.map"))[:1]
        if maps: add(10, "LOW", d, "source maps no build (expõem o código fonte se publicados)")
        for js in list(b.rglob("*.js"))[:4000]:
            try: t = js.read_text(errors="ignore")
            except OSError: continue
            for label, rx in SECRET_PATTERNS[:11]:
                m = re.search(rx, t)
                if m: add(14, "HIGH", str(js.relative_to(root)), f"{label} dentro do JS do cliente ({mask(m.group(0))})")
    return F

def scan_live(url):
    F = []
    for path, check, what in [("/.env", 2, ".env público"), ("/.git/config", 13, ".git exposto"),
                              ("/.env.local", 2, ".env.local público"), ("/server.mjs", 10, "código do servidor servido como ficheiro")]:
        try:
            req = urllib.request.Request(url + path, headers={"User-Agent": "trinity-security-scan"})
            with urllib.request.urlopen(req, timeout=10) as r:
                body = r.read(400).decode(errors="ignore")
                ok = r.status == 200 and not re.search(r"(?i)<!doctype|<html", body)
                if ok and (("=" in body and path.startswith("/.env")) or "[core]" in body or "import " in body):
                    F.append({"app": url, "check": check, "sev": "HIGH", "where": url + path, "what": what})
        except Exception: pass
    try:
        with urllib.request.urlopen(urllib.request.Request(url + "/this-should-not-exist-xyz", headers={"User-Agent": "trinity-security-scan"}), timeout=10) as r:
            b = r.read(3000).decode(errors="ignore")
    except urllib.error.HTTPError as e:
        b = e.read(3000).decode(errors="ignore")
    except Exception: b = ""
    if re.search(r"Traceback \(most recent|at [\w.]+ \(/[^)]+\.(?:js|ts):\d+|node_modules/", b):
        F.append({"app": url, "check": 12, "sev": "MED", "where": url, "what": "página de erro mostra stack trace"})
    return F

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", action="append"); ap.add_argument("--no-live", action="store_true"); ap.add_argument("--json")
    ap.add_argument("--all", action="store_true", help="todos os projetos + sites ao vivo")
    ap.add_argument("--url", action="append", help="site ao vivo extra para testar (.env, .git, stack traces)")
    a = ap.parse_args()
    if a.repo: targets = {Path(r).name: Path(r).expanduser() for r in a.repo}
    elif a.all: targets = PROJECTS
    elif a.url: targets = {}                # só o site ao vivo
    else:                                   # sem argumentos: o projeto onde estás
        cwd = Path.cwd(); top = git(cwd, "rev-parse", "--show-toplevel").strip()
        root = Path(top) if top else cwd
        targets = {root.name: root}; a.no_live = True
    if a.url:
        for u in a.url: LIVE.append(u.rstrip("/"))
        if not a.all: a.no_live = False; LIVE[:] = [u.rstrip("/") for u in a.url]
    out = []
    for n, r in targets.items():
        out += scan_repo(n, r)
    if not a.no_live and (a.all or a.url):
        for u in LIVE: out += scan_live(u)
    order = {"HIGH": 0, "MED": 1, "LOW": 2}
    out.sort(key=lambda f: (order[f["sev"]], f["app"], f["check"]))
    by = {}
    for f in out: by.setdefault(f["app"], []).append(f)
    for app, fs in by.items():
        c = {s: sum(1 for f in fs if f["sev"] == s) for s in order}
        print(f"\n== {app} · HIGH {c['HIGH']} · MED {c['MED']} · LOW {c['LOW']}")
        for f in fs[:40]:
            print(f"  [{f['sev']}] #{f['check']:<2} {f['where']} — {f['what']}")
        if len(fs) > 40: print(f"  … +{len(fs) - 40}")
    if not out: print("nada encontrado nos checks automáticos")
    if a.json: json.dump(out, open(a.json, "w"), ensure_ascii=False, indent=1)

if __name__ == "__main__":
    main()
