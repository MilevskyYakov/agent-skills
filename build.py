"""Neon SVG assets for the agent-skills README (same "Night City" palette as the profile).

Run: python3 build.py  -> writes assets/*.svg
"""
from pathlib import Path
from textwrap import wrap
from xml.sax.saxutils import escape

OUT = Path(__file__).parent / "assets"

C = {"bg": "#0d0b03", "tx": "#fff9d6", "mut": "#a39a5c", "y": "#fcee0a", "c": "#00f0ff", "r": "#ff003c"}
FONT = "'JetBrains Mono','Fira Code',ui-monospace,SFMono-Regular,Menlo,Consolas,'DejaVu Sans Mono',monospace"
CHAR = 0.6  # monospace advance per font-size unit

# slug, command, tag, description, accent
GROUPS = [
    ("decide", [
        ("grill", "/grill", "ORIGINAL", "Interviews you one decision at a time, with a recommended answer, until the plan has no open forks.", "y"),
        ("hermes-council", "/sovetniki", "ORIGINAL", "Several expert perspectives argue a decision, then one synthesis with risks and a next step.", "c"),
        ("questionnaire", "/questionnaire", "ADAPTED", "Turns missing knowledge into a clear questionnaire for the person who actually knows.", "r"),
        ("domain-modeling", "/domain-modeling", "ADAPTED", "Shared glossary and domain model, so people and agents use the same words.", "y"),
        ("spec", "/spec", "ADAPTED", "Creates and keeps a living specification: scope, rules, acceptance criteria.", "c"),
    ]),
    ("build", [
        ("issue", "/issue", "ADAPTED", "Agent-ready GitHub Issues: context, boundaries, acceptance criteria, checks.", "r"),
        ("triage", "/triage", "ADAPTED", "Checks whether tasks are still relevant and ready before anyone starts.", "y"),
        ("team", "/team", "ADAPTED", "Runs an agreed task package with several agents up to a verified merge.", "c"),
        ("prototype", "/prototype", "ADAPTED", "Throwaway logic and UI variants to compare before real code is written.", "r"),
        ("workflow-design", "/workflow", "ADAPTED", "Turns a recurring job into a repeatable workflow with clear inputs and done criteria.", "y"),
    ]),
    ("review & ship", [
        ("arch-review", "/arch-review", "ADAPTED", "Architecture review of a chosen path with a local HTML report of deepening options.", "c"),
        ("super_code_review", "/super_code_review", "REMIX", "Review-only audit on two axes: does it work, and is the code built to last.", "r"),
        ("taskfinish", "/taskfinish", "ORIGINAL", "Closes one task end to end: checks, PR, merge, status update, cleanup.", "y"),
        ("handoff-create", "/handoff-create", "REMIX", "Hands work to a fresh agent session or a document without losing decisions.", "c"),
        ("checktext", "/checktext", "REMIX", "Editorial interview from raw thoughts to clean text, plus a grader for AI cliches.", "r"),
    ]),
]


def defs(w: int, h: int) -> str:
    return f"""<defs>
  <filter id="glow" x="-20%" y="-50%" width="140%" height="200%">
    <feGaussianBlur stdDeviation="3" result="b1"/><feGaussianBlur stdDeviation="8" result="b2"/>
    <feMerge><feMergeNode in="b2"/><feMergeNode in="b1"/><feMergeNode in="SourceGraphic"/></feMerge>
  </filter>
  <filter id="soft" x="-10%" y="-10%" width="120%" height="120%">
    <feGaussianBlur stdDeviation="2" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
  </filter>
  <pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse">
    <path d="M24 0H0V24" fill="none" stroke="{C['y']}" stroke-opacity=".07"/>
  </pattern>
  <pattern id="scan" width="4" height="3" patternUnits="userSpaceOnUse">
    <rect width="4" height="1" y="2" fill="#000" fill-opacity=".28"/>
  </pattern>
  <radialGradient id="g1" cx="0" cy="0" r="1" gradientUnits="userSpaceOnUse" gradientTransform="translate(0 0) scale({w*0.7} {h*1.2})">
    <stop stop-color="{C['y']}" stop-opacity=".16"/><stop offset="1" stop-color="{C['y']}" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="g2" cx="0" cy="0" r="1" gradientUnits="userSpaceOnUse" gradientTransform="translate({w} {h}) scale({w*0.6} {h*1.1})">
    <stop stop-color="{C['c']}" stop-opacity=".14"/><stop offset="1" stop-color="{C['c']}" stop-opacity="0"/>
  </radialGradient>
  <linearGradient id="bar" x1="0" x2="1"><stop stop-color="{C['y']}"/><stop offset=".5" stop-color="{C['c']}"/><stop offset="1" stop-color="{C['r']}"/></linearGradient>
</defs>"""


def svg(w: int, h: int, body: str) -> str:
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" font-family="{FONT}">{defs(w, h)}{body}</svg>\n'


def frame(w: int, h: int, body: str, border: str = C["y"]) -> str:
    return svg(w, h, f"""
<rect width="{w}" height="{h}" rx="14" fill="{C['bg']}"/>
<rect width="{w}" height="{h}" rx="14" fill="url(#grid)"/>
<rect width="{w}" height="{h}" rx="14" fill="url(#g1)"/>
<rect width="{w}" height="{h}" rx="14" fill="url(#g2)"/>
{body}
<rect width="{w}" height="{h}" rx="14" fill="url(#scan)"/>
<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="13.5" fill="none" stroke="{border}" stroke-opacity=".55" filter="url(#soft)"/>""")


def header() -> str:
    w, h, x0 = 900, 210, 40
    title = "agent-skills"
    fs, y0 = 54, 92
    glitch = ('<animate attributeName="x" dur="4s" repeatCount="indefinite" '
              'keyTimes="0;0.86;0.88;0.9;0.92;0.94;1" values="{a};{a};{b};{a};{c};{a};{a}"/>')
    tx = x0 + 40
    body = [
        f'<text x="{x0}" y="{y0}" font-size="{fs}" font-weight="800" fill="{C["c"]}" filter="url(#glow)">&gt;</text>',
        f'<text x="{tx-3}" y="{y0}" font-size="{fs}" font-weight="800" fill="{C["r"]}" opacity=".85">{title}{glitch.format(a=tx-3, b=tx-11, c=tx+1)}</text>',
        f'<text x="{tx+3}" y="{y0}" font-size="{fs}" font-weight="800" fill="{C["c"]}" opacity=".85">{title}{glitch.format(a=tx+3, b=tx+11, c=tx-1)}</text>',
        f'<text x="{tx}" y="{y0}" font-size="{fs}" font-weight="800" fill="{C["y"]}" filter="url(#glow)">{title}</text>',
    ]
    end = tx + len(title) * fs * CHAR + 8
    body.append(f'<rect x="{end:.0f}" y="{y0-fs*0.78:.0f}" width="{fs*0.5:.0f}" height="{fs*0.86:.0f}" fill="{C["r"]}" filter="url(#glow)">'
                '<animate attributeName="opacity" values="1;0;1" dur="1s" calcMode="discrete" repeatCount="indefinite"/></rect>')
    body.append(f'<text x="{x0}" y="{y0+48}" font-size="21" fill="{C["mut"]}">//<tspan fill="{C["y"]}" filter="url(#soft)"> how I ship products together with AI agents</tspan></text>')
    body.append(f'<text x="{x0}" y="{y0+82}" font-size="15" fill="{C["mut"]}">15 skills · decide → build → review &amp; ship · Claude Code · Codex · Hermes</text>')
    body.append(f'<rect x="{x0}" y="{h-16}" width="{w-2*x0}" height="3" rx="1.5" fill="url(#bar)" filter="url(#glow)"/>')
    return frame(w, h, "".join(body))


def section(label: str) -> str:
    w, h = 900, 56
    tw = len(label) * 20 * CHAR
    return svg(w, h,
               f'<text x="20" y="36" font-size="20" font-weight="800" fill="{C["y"]}" filter="url(#glow)">'
               f'<tspan fill="{C["c"]}">&gt;_ </tspan>{escape(label)}</text>'
               f'<rect x="{20+tw+60:.0f}" y="28" width="{w-tw-100:.0f}" height="2" fill="url(#bar)" opacity=".8" filter="url(#soft)"/>')


def card(cmd: str, tag: str, desc: str, accent: str) -> str:
    w, h = 290, 150
    tw = len(tag) * 10 * CHAR + 14
    body = [
        f'<rect x="18" y="16" width="{tw:.0f}" height="18" rx="3" fill="{accent}" fill-opacity=".12" stroke="{accent}" stroke-opacity=".8"/>'
        f'<text x="{18+tw/2:.0f}" y="29" font-size="10" font-weight="700" text-anchor="middle" fill="{accent}">{tag}</text>',
        f'<text x="18" y="62" font-size="{16 if len(cmd) < 17 else 14}" font-weight="800" fill="{accent}" filter="url(#glow)">{escape(cmd)}</text>',
    ]
    for i, ln in enumerate(wrap(desc, 38)[:3]):
        body.append(f'<text x="18" y="{88+i*17}" font-size="11.5" fill="{C["tx"]}">{escape(ln)}</text>')
    return frame(w, h, "".join(body), border=accent)


def main() -> None:
    OUT.mkdir(exist_ok=True)
    (OUT / "header.svg").write_text(header(), encoding="utf-8")
    for label, skills in GROUPS:
        (OUT / f"sec-{label.split()[0]}.svg").write_text(section(label), encoding="utf-8")
        for slug, cmd, tag, desc, acc in skills:
            (OUT / f"skill-{slug}.svg").write_text(card(cmd, tag, desc, C[acc]), encoding="utf-8")
    print("assets written")


if __name__ == "__main__":
    main()
