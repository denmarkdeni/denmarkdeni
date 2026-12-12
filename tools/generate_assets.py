"""
Generates the animated SVG assets for the GitHub profile README.
Run from the repo root:  python tools/generate_assets.py
Edit PROJECTS / SKILLS / QUOTE below, re-run, commit the new files in /assets.
"""
import json, os
from xml.sax.saxutils import escape

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets")
ICONS = json.load(open(os.path.join(os.path.dirname(__file__), "icons.json")))

NAME = "Maria Deniston"
ROLES = ["Django Developer", "Problem Solver", "Tech Trainer"]
QUOTE = "\u201cTech is not just code. It\u2019s the power to turn ideas into solutions.\u201d"
GH_USER = "denmarkdeni"

PROJECTS = [
    ("Organ Connect", "Platform connecting organ donors, recipients, doctors & hospitals", "organ_connect"),
    ("FakeDetect", "AI-powered system to identify fake products using seller/product history", "FakeDetect"),
    ("Estate Connect", "Real estate ecosystem connecting dealers, engineers & customers", "Estate_Connect"),
    ("Forensic AI", "Evidence analysis platform for investigators & analysts", "ForensicAi"),
    ("Vacation Jobs", "Micro-job platform for earning in free time", "Vacation_Jobs"),
    ("Dyslexi Mate", "Assistive tool to convert text/PDF for dyslexic students", "DyslexiMate"),
]
# (label, icon key in icons.json or None for text glyph)
SKILLS = [("Python", "python"), ("Django", "django"), ("HTML5", "html"), ("CSS3", "css"),
          ("JavaScript", "js"), ("React", "react"), ("Git", "git"), ("Docker", "docker"),
          ("MongoDB", "mongodb"), ("SQLite", "sqlite"), ("C#", None), (".NET", "dotnet")]

G_BLUE, G_RED, G_YELLOW, G_GREEN = "#4285F4", "#EA4335", "#FBBC05", "#34A853"
GOOGLE = [G_BLUE, G_RED, G_YELLOW, G_GREEN]

SANS = "'Segoe UI', -apple-system, BlinkMacSystemFont, Roboto, 'Helvetica Neue', Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, 'Liberation Mono', monospace"

THEMES = {
    "dark":  dict(panel="#161b22", border="#30363d", text="#e6edf3", muted="#8b949e"),
    "light": dict(panel="#f6f8fa", border="#d0d7de", text="#1f2328", muted="#59636e"),
}
# Brand colours that are too dark / too light for a given theme
ICON_FIX = {
    "dark":  {"django": "#44B78B", "sqlite": "#0F80CC", "css": "#A77BDC", "dotnet": "#8A6CF0", "python": "#4B8BBE", "docker": "#2496ED"},
    "light": {"js": "#D9B500", "docker": "#2496ED", "react": "#149ECA", "css": "#663399"},
}

REDUCED = "@media (prefers-reduced-motion: reduce){*{animation:none !important}}"


def write(name, svg):
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(svg)


def header(w, h, label, css, defs=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'role="img" aria-label="{escape(label)}">\n<style>\n{css}\n{REDUCED}\n</style>\n<defs>{defs}</defs>\n')


# ---------------------------------------------------------------- name banner
def name_banner(t, c):
    W, H = 900, 200
    rx, ry, rw, rh = 170, 20, 560, 100
    import math
    P = 2 * (rw - rh) + math.pi * rh   # perimeter of the pill (rx = rh/2)
    css = f"""
.name{{font-family:{SANS};font-size:50px;font-weight:700;fill:{c['text']};letter-spacing:.5px;animation:rise 1.1s ease-out both}}
.sub{{font-family:{SANS};font-size:20px;font-weight:400;fill:{c['muted']};letter-spacing:.3px;animation:rise 1.1s .35s ease-out both}}
.sep{{fill:{c['border']}}}
.ring{{fill:none;stroke-width:4;stroke-dasharray:{P/4:.2f} {P*3/4:.2f};animation:spin 6s linear infinite}}
.glow{{opacity:.4;filter:url(#blur)}}
@keyframes spin{{from{{stroke-dashoffset:0}}to{{stroke-dashoffset:-{P:.2f}}}}}
@keyframes rise{{from{{opacity:0;transform:translateY(8px)}}to{{opacity:1;transform:translateY(0)}}}}"""
    defs = '<filter id="blur" x="-10%" y="-40%" width="120%" height="180%"><feGaussianBlur stdDeviation="5"/></filter>'
    s = header(W, H, f"{NAME} - {', '.join(ROLES)}", css, defs)
    s += f'<rect x="{rx}" y="{ry}" width="{rw}" height="{rh}" rx="50" fill="none" stroke="{c["border"]}" stroke-width="2"/>\n'
    for cls in ("ring glow", "ring"):
        s += f'<g>'
        for k, col in enumerate(GOOGLE):
            s += (f'<rect class="{cls}" x="{rx}" y="{ry}" width="{rw}" height="{rh}" rx="50" '
                  f'stroke="{col}" stroke-dashoffset="{-k * P / 4:.2f}" style="animation-delay:-{1.5 * k}s"/>')
        s += '</g>\n'
    s += f'<text class="name" x="{W/2}" y="{ry + rh/2 + 18}" text-anchor="middle">{escape(NAME)}</text>\n'
    sub = "   |   ".join(escape(r) for r in ROLES)
    s += (f'<text class="sub" x="{W/2}" y="166" text-anchor="middle" xml:space="preserve" '
          f'style="white-space:pre">{sub}</text>\n</svg>\n')
    return s


# ---------------------------------------------------------------- skills
def skills(t, c):
    PW, PH, GAP, X0, Y0 = 140, 46, 12, 10, 16
    W, H = 920, 132
    css = f"""
.pill{{fill:{c['panel']};stroke:{c['border']};stroke-width:1.2}}
.lbl{{font-family:{SANS};font-size:14px;font-weight:600;fill:{c['text']}}}
.glyph{{font-family:{SANS};font-size:13px;font-weight:800;text-anchor:middle}}
.bob{{animation:bob 3.6s ease-in-out infinite}}
@keyframes bob{{0%,100%{{transform:translateY(0)}}50%{{transform:translateY(-5px)}}}}"""
    s = header(W, H, "Tech stack: " + ", ".join(l for l, _ in SKILLS), css)
    for i, (label, key) in enumerate(SKILLS):
        col, row = i % 6, i // 6
        x, y = X0 + col * (PW + GAP), Y0 + row * (PH + 14)
        s += f'<g transform="translate({x},{y})"><g class="bob" style="animation-delay:-{i * 0.3:.1f}s">\n'
        s += f'<rect class="pill" width="{PW}" height="{PH}" rx="12"/>\n'
        if key:
            color = ICON_FIX[t].get(key, "#" + ICONS[key]["hex"])
            s += f'<rect x="10" y="9" width="28" height="28" rx="8" fill="{color}" fill-opacity=".14"/>\n'
            s += f'<g transform="translate(14,13) scale(.8333)"><path fill="{color}" d="{ICONS[key]["path"]}"/></g>\n'
        else:  # C# has no icon in the icon set: draw a glyph
            color = "#9B4F96"
            s += f'<rect x="10" y="9" width="28" height="28" rx="8" fill="{color}" fill-opacity=".14"/>\n'
            s += f'<text class="glyph" x="24" y="28" fill="{color}">C#</text>\n'
        s += f'<text class="lbl" x="48" y="28">{escape(label)}</text>\n</g></g>\n'
    return s + "</svg>\n"


# ---------------------------------------------------------------- projects carousel
def projects(t, c):
    W, H = 880, 240
    SLOT = 5.0
    N = len(PROJECTS)
    T = SLOT * N
    slot_pct = 100 / N
    accents = [G_BLUE, G_RED, G_YELLOW, G_GREEN, G_BLUE, G_RED]
    css = f"""
.panel{{fill:{c['panel']};stroke:{c['border']};stroke-width:1.5}}
.track{{fill:{c['border']}}}
.title{{font-family:{SANS};font-size:32px;font-weight:700;fill:{c['text']}}}
.desc{{font-family:{SANS};font-size:18px;fill:{c['muted']}}}
.repo{{font-family:{MONO};font-size:15px;fill:{c['muted']}}}
.ghost{{font-family:{SANS};font-size:150px;font-weight:800;text-anchor:end}}
.card{{opacity:0;animation:card {T}s ease-in-out infinite}}
.c0{{opacity:1}}
.prog{{transform-box:fill-box;transform-origin:left center;transform:scaleX(0);animation:prog {T}s linear infinite}}
.dot{{fill:{c['border']};animation-duration:{T}s;animation-iteration-count:infinite}}
@keyframes card{{
 0%{{opacity:0;transform:translateX(36px)}}
 2.4%{{opacity:1;transform:translateX(0)}}
 {slot_pct - 2.2:.2f}%{{opacity:1;transform:translateX(0)}}
 {slot_pct:.2f}%{{opacity:0;transform:translateX(-36px)}}
 100%{{opacity:0;transform:translateX(-36px)}}}}
@keyframes prog{{0%,2.4%{{transform:scaleX(0)}}{slot_pct:.2f}%{{transform:scaleX(1)}}100%{{transform:scaleX(1)}}}}"""
    for nm, col in zip("BRYG", GOOGLE):
        css += f"\n@keyframes dot{nm}{{0%,{slot_pct - 0.01:.2f}%{{fill:{col}}}{slot_pct:.2f}%,100%{{fill:{c['border']}}}}}"
    s = header(W, H, "Featured projects: " + ", ".join(p[0] for p in PROJECTS), css)
    s += f'<rect class="panel" x="1" y="1" width="878" height="238" rx="18"/>\n'
    s += f'<rect class="track" x="64" y="204" width="752" height="3" rx="1.5"/>\n'
    for i, (title, desc, repo) in enumerate(PROJECTS):
        a = accents[i % len(accents)]
        s += f'<g class="card c{i}" style="animation-delay:{i * SLOT}s">\n'
        s += f'<text class="ghost" x="840" y="186" fill="{a}" fill-opacity=".12">{i + 1:02d}</text>\n'
        s += f'<rect x="40" y="48" width="5" height="116" rx="2.5" fill="{a}"/>\n'
        s += f'<text class="title" x="64" y="84">{escape(title)}</text>\n'
        s += f'<text class="desc" x="64" y="122">{escape(desc)}</text>\n'
        s += f'<text class="repo" x="64" y="160">github.com/{GH_USER}/{escape(repo)}</text>\n'
        s += f'<rect class="prog" x="64" y="204" width="752" height="3" rx="1.5" fill="{a}"/>\n</g>\n'
    start = W / 2 - (N - 1) * 9
    for i in range(N):
        nm = "BRYG"[GOOGLE.index(accents[i % len(accents)])]
        s += f'<circle class="dot" cx="{start + i * 18}" cy="224" r="3.5" style="animation-name:dot{nm};animation-delay:{i * SLOT}s"/>\n'
    return s + "</svg>\n"


# ---------------------------------------------------------------- typing quote
def quote(t, c):
    W, H = 920, 90
    STEP, FS = 12.0, 20
    n = len(QUOTE)
    T, TYPE = 11.0, 0.46          # total seconds, fraction of loop spent typing
    x0 = (W - n * STEP) / 2
    css = f"""
.ch{{font-family:{MONO};font-size:{FS}px;fill:{c['text']};text-anchor:middle;animation-duration:{T}s;animation-iteration-count:infinite;animation-timing-function:linear}}
.mv{{animation:mv {T}s steps({n}) infinite}}
.vis{{animation:vis {T}s linear infinite}}
.cur{{fill:{G_BLUE};animation:blink 1s steps(1) infinite}}
@keyframes mv{{0%{{transform:translateX(0)}}{TYPE * 100:.2f}%{{transform:translateX({n * STEP}px)}}100%{{transform:translateX({n * STEP}px)}}}}
@keyframes vis{{0%,92.9%{{opacity:1}}93%,100%{{opacity:0}}}}
@keyframes blink{{0%,49%{{opacity:1}}50%,100%{{opacity:0}}}}"""
    for i in range(n):
        p = i / n * TYPE * 100
        css += f"\n@keyframes k{i}{{0%,{p:.2f}%{{opacity:0}}{p + 0.01:.2f}%,92%{{opacity:1}}93%,100%{{opacity:0}}}}"
    s = header(W, H, QUOTE, css)
    for i, ch in enumerate(QUOTE):
        if ch == " ":
            continue
        s += f'<text class="ch" x="{x0 + i * STEP + STEP / 2:.1f}" y="50" style="animation-name:k{i}">{escape(ch)}</text>\n'
    s += f'<g class="vis"><g class="mv"><rect class="cur" x="{x0 - 1:.1f}" y="30" width="2.5" height="26" rx="1"/></g></g>\n'
    return s + "</svg>\n"


# ---------------------------------------------------------------- divider (theme neutral)
def divider():
    W, H = 880, 4
    stops = "".join(f'<stop offset="{i / 4}" stop-color="{col}"/>' for i, col in enumerate(GOOGLE + [G_BLUE]))
    css = f"""
.flow{{animation:flow 7s linear infinite}}
@keyframes flow{{from{{transform:translateX(0)}}to{{transform:translateX({W}px)}}}}"""
    defs = (f'<linearGradient id="g" gradientUnits="userSpaceOnUse" x1="0" x2="{W}" y1="0" y2="0" spreadMethod="repeat">{stops}</linearGradient>'
            f'<clipPath id="c"><rect width="{W}" height="{H}" rx="2"/></clipPath>')
    s = header(W, H, "", css, defs).replace('role="img" aria-label=""', 'aria-hidden="true"')
    s += f'<g clip-path="url(#c)"><rect class="flow" x="{-W}" y="0" width="{2 * W}" height="{H}" fill="url(#g)" opacity=".85"/></g>\n</svg>\n'
    return s


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for t, c in THEMES.items():
        write(f"name-{t}.svg", name_banner(t, c))
        write(f"skills-{t}.svg", skills(t, c))
        write(f"projects-{t}.svg", projects(t, c))
        write(f"quote-{t}.svg", quote(t, c))
    write("divider.svg", divider())
    print("Generated assets in", OUT)
