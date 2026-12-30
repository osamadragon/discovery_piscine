import os, re, sys, json, urllib.request, urllib.error

GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"
GROQ_MODEL = "openai/gpt-oss-120b"
TEMPERATURE = 0.3
MAX_TOKENS = 400
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
CANDIDATES_FILE = os.path.join(SCRIPT_DIR, "candidates.txt")

def load_env():
    for p in (os.path.join(SCRIPT_DIR, ".env"), os.path.join(os.path.dirname(SCRIPT_DIR), ".env")):
        if os.path.exists(p):
            with open(p, "r", encoding="utf-8") as f:
                for line in f:
                    line = line.strip()
                    if line and not line.startswith("#") and "=" in line:
                        k, v = line.split("=", 1)
                        os.environ[k.strip()] = v.strip()
            return
    sys.exit("[ERROR] .env not found")

def call_ai(system_prompt, user_prompt):
    key = os.environ.get("GROQ_API_KEY", "").strip()
    if not key or key == "your_key_here":
        sys.exit("[ERROR] Put your real GROQ_API_KEY in agent1/.env")
    payload = json.dumps({
        "model": GROQ_MODEL,
        "messages": [
            {"role": "system", "content": system_prompt.strip()},
            {"role": "user", "content": user_prompt.strip()},
        ],
        "temperature": TEMPERATURE,
        "max_tokens": MAX_TOKENS,
    }).encode("utf-8")
    req = urllib.request.Request(
        GROQ_URL,
        data=payload,
        headers={
            "Authorization": f"Bearer {key}",
            "Content-Type": "application/json",
            "User-Agent": "python-urllib/3",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return json.loads(resp.read().decode("utf-8"))["choices"][0]["message"]["content"].strip()
    except urllib.error.HTTPError as e:
        sys.exit(f"[ERROR] HTTP {e.code}: {e.read().decode('utf-8')}")

def load_candidates(path=CANDIDATES_FILE):
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()
    out = []
    for chunk in re.split(r"^---$", text, flags=re.MULTILINE):
        lines = [l for l in chunk.splitlines() if not l.strip().startswith("#")]
        clean = "\n".join(lines).strip()
        if clean:
            out.append(clean)
    return out

def format_cards(cards):
    blocks = []
    for i, c in enumerate(cards, 1):
        lines = "\n".join(f"            <p>{l.strip()}</p>" if l.strip() else "            <br>" for l in c.splitlines())
        blocks.append(f'        <div class="card">\n            <div class="card-number">Candidate {i}</div>\n{lines}\n        </div>')
    return "\n\n".join(blocks)

HTML_OUTPUT_FILE = os.path.join(SCRIPT_DIR, "index.html")
USER_PROMPT_TEMPLATE = """Here is the candidate profile to summarize:

{candidate_profile}

Write a summary following the format defined in your instructions."""

SYSTEM_PROMPT_LABELED = """You are an HR recruiter producing ATS-friendly candidate cards.
Output ONLY these exact lines with no intro or outro:
CANDIDATE: [Name] - [Current or last role, or "Unknown"]
SKILLS:
- [Skill 1]
- [Skill 2]
- [Skill 3]
VERDICT: [One sentence assessment. If key fields are "unknown" or missing, write "Insufficient data; hold for review." and never invent facts.]
Rules: Maximum 3 bullet points under SKILLS (use "Not provided" if missing)."""

SYSTEM_PROMPT_PROSE = """You are an HR recruiter writing compliant plain-prose candidate summaries.
Write 2 to 3 complete sentences only.
Do NOT use field labels (such as PROFILE, CANDIDATE, SKILLS, VERDICT), colons as headers, or bullet points.
Include name, role, top skills, and a brief hiring verdict when present.
If the profile is incomplete or marked unknown, state plainly that no candidate details are on file and no evaluation can be made yet, without inventing facts."""

if __name__ == "__main__":
    load_env()
    cands = load_candidates()
    labeled = [call_ai(SYSTEM_PROMPT_LABELED, USER_PROMPT_TEMPLATE.format(candidate_profile=p)) for p in cands]
    prose = [call_ai(SYSTEM_PROMPT_PROSE, USER_PROMPT_TEMPLATE.format(candidate_profile=p)) for p in cands]
    html = f'<!DOCTYPE html><html><head><meta charset="utf-8"><title>HR Dashboard</title><link rel="stylesheet" href="style.css"></head><body><header class="site-header"><h1 class="publication-name">HR Dashboard</h1></header><main class="container"><h2 class="section-title">Labeled Format</h2><div class="cards-grid">{format_cards(labeled)}</div><h2 class="section-title">Plain Prose Format</h2><div class="cards-grid">{format_cards(prose)}</div></main><footer class="site-footer">Agentic 1x0</footer></body></html>'
    open(HTML_OUTPUT_FILE, "w", encoding="utf-8").write(html)
