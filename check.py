"""Guardrails for this site. Each check exists because the AI got that thing wrong once (see MISTAKES.md).

Run: python check.py [folder]. Exits 1 if anything fails. Standard library only.
"""
import subprocess
import re
import sys
from pathlib import Path

root = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).parent)
html = (root / "index.html").read_text(encoding="utf-8")
css = (root / "style.css").read_text(encoding="utf-8")
failures = []

# 1. Contrast (MISTAKES #5, #7). Each pair is (foreground, background, minimum ratio).
PAIRS = [
    ("--ink", "--bg", 4.5), ("--muted", "--bg", 4.5), ("--muted", "--soft", 4.5),
    ("--blue", "--bg", 4.5), ("--blue", "--soft", 4.5),
    ("--live", "--bg", 4.5), ("--dev", "--soft", 4.5),
    ("#ffffff", "--blue", 3.0),  # white logo mark on blue
    ("--blue", "--bg", 3.0), ("--icon-dev", "--soft", 3.0),  # card icons
]
colours = dict(re.findall(r"(--[\w-]+):\s*(#[0-9a-fA-F]{6})", css))

def luminance(hex_colour):
    channels = [int(hex_colour[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    r, g, b = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in channels]
    return 0.2126 * r + 0.7152 * g + 0.0722 * b

for fg, bg, minimum in PAIRS:
    a, b = colours.get(fg, fg), colours.get(bg, bg)
    hi, lo = sorted([luminance(a), luminance(b)], reverse=True)
    ratio = (hi + 0.05) / (lo + 0.05)
    if ratio < minimum:
        failures.append(f"contrast {fg} on {bg}: {ratio:.2f}:1, needs {minimum}:1")

# 2. Banned claims in visible text (MISTAKES #2, #3, #4, #12): wrong regulator, certifications,
#    launch/phase wording, dates and percentages.
text = re.sub(r"<[^>]+>", " ", re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", html, flags=re.S))
BANNED = {
    r"\bFDA\b|510\(k\)|\bCE mark": "non-Canadian regulator",
    r"certif": "certification claim",
    r"\blaunch": "launch wording",
    r"\bphase\b": "phase wording",
    r"\bQ[1-4]\b|\b(19|20)\d{2}\b": "date",
    r"\d\s?%": "percentage",
}
for pattern, label in BANNED.items():
    for m in re.finditer(pattern, text, flags=re.I):
        failures.append(f"banned claim ({label}): '{text[max(0, m.start() - 30):m.end() + 30].strip()}'")

# 3. Every card says what operating means or what's missing, and nothing In development looks open (MISTAKES #1, #4).
cards = re.findall(r'<li class="card( planned)?">(.*?)</li>', html, flags=re.S)
for planned, body in cards:
    name = re.search(r"<h3>(.*?)</h3>", body).group(1)
    need = ["What's still missing:", "In development, not open"] if planned else ["Operating means:", "Operating"]
    for phrase in need:
        if phrase not in body:
            failures.append(f"card '{name}' is missing '{phrase}'")
if sum(1 for p, _ in cards if not p) != 3 or sum(1 for p, _ in cards if p) != 3:
    failures.append("need exactly 3 Operating and 3 In-development cards")

# 4. The footer's mistake count matches MISTAKES.md.
logged = len(re.findall(r"^\| \d+ \|", (root / "MISTAKES.md").read_text(encoding="utf-8"), flags=re.M))
claimed = re.search(r"(\d+) things the AI got wrong", html)
if not claimed or int(claimed.group(1)) != logged:
    failures.append(f"footer claims {claimed.group(1) if claimed else 'no'} mistakes, MISTAKES.md has {logged}")

# 5. Every link works (MISTAKES #6), and the live site is public, not behind Netlify's login (MISTAKES #10).
#    Local links must exist; web links must load.
#    A sourced link must also still contain the sentence the page relies on.
LIVE = "https://northlake-medtech.netlify.app/"
SOURCE_SAYS = {
    "application-new-amended-licence.html": "Class II, III and IV medical devices must be licensed",
}
for href in re.findall(r'href="([^"#]+)"', html) + [LIVE]:
    if href.startswith("http"):
        # curl with its default user agent: canada.ca stalls Python's HTTP client and unknown agents, but serves curl.
        out = subprocess.run(
            ["curl", "-sSL", "--compressed", "--max-time", "30", "--retry", "3", "--retry-all-errors",
             "-w", "\n%{http_code}", href],
            capture_output=True, text=True, encoding="utf-8", errors="replace",
        )
        page, _, status = out.stdout.rpartition("\n")
        if out.returncode or not status.startswith("2"):
            failures.append(f"link {href}: HTTP {status or out.stderr.strip()}")
        elif "Login Redirect" in page[:500]:
            failures.append(f"link {href}: behind a login wall")
        for key, phrase in SOURCE_SAYS.items():
            if key in href and phrase not in " ".join(page.split()):
                failures.append(f"source {href} no longer says '{phrase}'")
    elif not (root / href).exists():
        failures.append(f"link {href}: file not found")

if failures:
    print("FAILED:\n  " + "\n  ".join(failures))
    sys.exit(1)
print(f"All checks passed: {len(PAIRS)} contrast pairs, {len(cards)} cards, {logged} logged mistakes, links OK.")
