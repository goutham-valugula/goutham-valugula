#!/usr/bin/env python3
"""Generate the SVG artwork used by README.md (project cards, featured card, tagline).

Standard library only. Run from the repository root:  python tools/build_assets.py
Edit PROJECTS or FEATURED below and re-run to refresh the cards.
"""
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parent.parent / "assets"
FONT = "'Segoe UI', -apple-system, BlinkMacSystemFont, 'Helvetica Neue', Arial, sans-serif"
NAVY_DEEP, NAVY, INK = "#040b1f", "#0a1a3c", "#0b1736"
TEXT, MUTED, SOFT = "#f4f7ff", "#a9bbdc", "#d9e4ff"

ACCENTS = {
    "gold": ("#ffc21a", "#ff8a3d"),
    "cyan": ("#19c3ff", "#2d7ff9"),
    "mint": ("#2ee6b6", "#19c3ff"),
    "violet": ("#b08bff", "#4d7cff"),
}

GLYPHS = {
    "skills": '<path d="M14 18h24M14 26h17M14 34h11"/><circle cx="39" cy="36" r="4" fill="{ink}" stroke="none"/>',
    "revise": '<rect x="12" y="11" width="19" height="25" rx="4"/><rect x="21" y="17" width="19" height="25" rx="4"/>',
    "pack": '<path d="M11 19l15-8 15 8v16l-15 8-15-8z"/><path d="M11 19l15 8 15-8M26 27v16"/>',
    "signal": '<path d="M13 28a13 13 0 0 1 13 13M13 16a25 25 0 0 1 25 25"/><circle cx="14" cy="40" r="3.5" fill="{ink}" stroke="none"/>',
    "scope": '<rect x="13" y="11" width="26" height="30" rx="5"/><path d="M19 21h14M19 28h9"/><path d="M27 35l3 3 6-7"/>',
    "table": '<rect x="11" y="13" width="30" height="26" rx="5"/><path d="M11 22h30M24 22v17"/>',
    "target": '<circle cx="26" cy="26" r="12"/><circle cx="26" cy="26" r="2.5" fill="{ink}" stroke="none"/><path d="M26 8v8M26 36v8M8 26h8M36 26h8"/>',
}

# name, category, accent, glyph, description lines, chips, badge, file
PROJECTS = [
    ("Revise", "DOCUMENT REVIEW", "violet", "revise",
     ("Private, line-by-line comparison of two document", "revisions. PDF, Word, text. Runs in your browser."),
     ["React", "TypeScript", "PDF.js"], "LIVE DEMO", "card-revise.svg"),
    ("PackProof", "WAREHOUSE", "gold", "pack",
     ("Local-first packing records: lot allocation, shipment", "photos, and a printable proof of what was packed."),
     ["JavaScript", "Offline", "No backend"], "LIVE DEMO", "card-packproof.svg"),
    ("SignalPatch", "SECURITY", "mint", "signal",
     ("A live review desk for small IT teams. Fresh NVD CVEs", "matched against CISA's Known Exploited catalog."),
     ["React", "TypeScript", "Vite"], "LIVE DEMO", "card-signalpatch.svg"),
    ("TabCheck", "DATA QUALITY", "cyan", "table",
     ("Catch CSV problems before a file reaches your CRM:", "ragged rows, duplicates, bad emails. Nothing uploaded."),
     ["React", "TypeScript", "Vite"], "OPEN SOURCE", "card-tabcheck.svg"),
    ("ScopeNote", "FREELANCE", "gold", "scope",
     ("Turn a client's extra request into a clear, priced and", "scheduled scope-change note. Copy it or save as PDF."),
     ["HTML", "CSS", "JavaScript"], "OPEN SOURCE", "card-scopenote.svg"),
    ("BountyPilot", "SECURITY RESEARCH", "cyan", "target",
     ("A scope-first notebook for authorized bug-bounty work:", "exact-host scope, evidence notes, report drafts."),
     ["JavaScript", "Python", "Local-first"], "LIVE DEMO", "card-bountypilot.svg"),
]

FEATURED = {
    "title": "Agent Skills by Gautix",
    "kicker": "OPEN SOURCE  ·  PORTABLE SKILL.MD WORKFLOWS",
    "lines": ("Focused workflows that make AI agents do real work:",
              "analysis, product discovery, finance, NDT invoicing, planning."),
    "chips": ["Claude Code", "Codex", "Gemini CLI", "Copilot", "Cursor"],
    "pill": "NEW  ·  NDT INVOICING SKILLS",
    "stats": [("33", "skills"), ("2", "tested scripts"), ("CI", "on every push"), ("MIT", "licensed")],
}


def defs(uid, accent):
    a, b = ACCENTS[accent]
    return f"""<defs>
    <linearGradient id="bg{uid}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{NAVY}"/><stop offset="1" stop-color="{NAVY_DEEP}"/></linearGradient>
    <linearGradient id="ac{uid}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>
    <linearGradient id="bd{uid}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{a}" stop-opacity=".95"/><stop offset=".55" stop-color="#2d7ff9" stop-opacity=".35"/><stop offset="1" stop-color="{b}" stop-opacity=".9"/></linearGradient>
    <radialGradient id="gl{uid}" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{a}" stop-opacity=".30"/><stop offset="1" stop-color="{a}" stop-opacity="0"/></radialGradient>
  </defs>"""


def glyph(kind, uid, x, y, scale=1.0):
    body = GLYPHS[kind].replace("{ink}", INK)
    return (f'<g transform="translate({x} {y}) scale({scale})">'
            f'<rect width="52" height="52" rx="16" fill="url(#ac{uid})"/>'
            f'<g fill="none" stroke="{INK}" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round">{body}</g></g>')


def chip_row(chips, x, y):
    out, cx = [], x
    for c in chips:
        w = int(len(c) * 7.3 + 24)
        out.append(f'<rect x="{cx}" y="{y}" width="{w}" height="26" rx="13" fill="#fff" fill-opacity=".07" stroke="#fff" stroke-opacity=".16"/>'
                   f'<text x="{cx + w / 2}" y="{y + 17.5}" text-anchor="middle" font-size="12.5" font-weight="600" fill="{SOFT}">{escape(c)}</text>')
        cx += w + 8
    return "".join(out)


def pill(text, right, y, accent, size=11):
    w = int(len(text) * size * 0.74 + 26)
    x = right - w
    a, _ = ACCENTS[accent]
    return (f'<rect x="{x}" y="{y}" width="{w}" height="24" rx="12" fill="{a}" fill-opacity=".16" stroke="{a}" stroke-opacity=".55"/>'
            f'<text x="{x + w / 2}" y="{y + 16}" text-anchor="middle" font-size="{size}" font-weight="700" letter-spacing="1.1" fill="{a}">{escape(text)}</text>')


def svg(w, h, uid, accent, inner, title, desc):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="t{uid} d{uid}" font-family="{FONT}">\n'
            f'  <title id="t{uid}">{escape(title)}</title><desc id="d{uid}">{escape(desc)}</desc>\n  {defs(uid, accent)}\n'
            f'  <rect width="{w}" height="{h}" rx="24" fill="url(#bg{uid})"/>\n'
            f'  <circle cx="{w - 70}" cy="30" r="150" fill="url(#gl{uid})"/>\n'
            f'  <path d="M0 {h - 34}C{w * .22} {h - 70} {w * .38} {h + 6} {w * .62} {h - 34}S{w * .88} {h - 66} {w} {h - 30}V{h}H0Z" fill="#fff" fill-opacity=".035"/>\n'
            f'  <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="23" fill="none" stroke="url(#bd{uid})" stroke-width="1.6"/>\n'
            f'  {inner}\n</svg>\n')


def project_card(i, p):
    name, cat, accent, kind, lines, chips, badge, fname = p
    uid = f"p{i}"
    a, _ = ACCENTS[accent]
    inner = (glyph(kind, uid, 28, 26)
             + f'<text x="96" y="52" font-size="25" font-weight="800" letter-spacing="-0.4" fill="{TEXT}">{escape(name)}</text>'
             + f'<text x="96" y="72" font-size="11" font-weight="700" letter-spacing="1.6" fill="{a}">{escape(cat)}</text>'
             + pill(badge, 540 - 26, 28, accent)
             + f'<text x="28" y="123" font-size="15.5" fill="{MUTED}">{escape(lines[0])}</text>'
             + f'<text x="28" y="146" font-size="15.5" fill="{MUTED}">{escape(lines[1])}</text>'
             + chip_row(chips, 28, 166))
    return fname, svg(540, 210, uid, accent, inner, f"{name} ({cat.title()})", " ".join(lines) + " Stack: " + ", ".join(chips) + ".")


def featured_card():
    f, uid, accent = FEATURED, "f0", "gold"
    a, _ = ACCENTS[accent]
    w, h = 1112, 262
    tiles, tx = [], 1112 - 32 - (4 * 118 + 3 * 12)
    for n, (big, small) in enumerate(f["stats"]):
        x = tx + n * 130
        tiles.append(f'<rect x="{x}" y="92" width="118" height="96" rx="18" fill="#fff" fill-opacity=".06" stroke="#fff" stroke-opacity=".14"/>'
                     f'<text x="{x + 59}" y="136" text-anchor="middle" font-size="32" font-weight="800" fill="{a}">{escape(big)}</text>'
                     f'<text x="{x + 59}" y="162" text-anchor="middle" font-size="12" font-weight="600" fill="{MUTED}">{escape(small)}</text>')
    inner = (glyph("skills", uid, 32, 32, 1.35)
             + f'<text x="118" y="68" font-size="36" font-weight="800" letter-spacing="-0.8" fill="{TEXT}">{escape(f["title"])}</text>'
             + f'<text x="120" y="94" font-size="12" font-weight="700" letter-spacing="1.8" fill="{a}">{escape(f["kicker"])}</text>'
             + pill(f["pill"], w - 32, 30, accent, 11)
             + f'<text x="32" y="140" font-size="15.5" fill="{SOFT}">{escape(f["lines"][0])}</text>'
             + f'<text x="32" y="164" font-size="15.5" fill="{SOFT}">{escape(f["lines"][1])}</text>'
             + "".join(tiles)
             + f'<text x="32" y="205" font-size="11" font-weight="700" letter-spacing="1.6" fill="{MUTED}">INSTALL GUIDES FOR</text>'
             + chip_row(f["chips"], 32, 214))
    return "card-agent-skills.svg", svg(w, h, uid, accent, inner, f["title"], " ".join(f["lines"]) + " 33 skills, 2 tested scripts, CI on every push, MIT licensed.")


def tagline():
    lines = [
        ("Open-source agent skills that ", "do real work"),
        ("Local-first tools: ", "your files never leave the browser"),
        ("Enterprise IT, translated into ", "practical AI"),
    ]
    w, h, dur = 1112, 64, 12
    texts = []
    for i, (plain, hot) in enumerate(lines):
        texts.append(
            f'<text x="{w / 2}" y="41" text-anchor="middle" font-size="26" font-weight="800" letter-spacing="-0.4" fill="{TEXT}" opacity="{1 if i == 0 else 0}">'
            f'{escape(plain)}<tspan fill="#ffc21a">{escape(hot)}</tspan>'
            f'<animate attributeName="opacity" values="0;1;1;0;0" keyTimes="0;0.06;0.27;0.33;1" dur="{dur}s" begin="{i * dur / 3}s" repeatCount="indefinite"/></text>')
    first = lines[0]
    static = f"{first[0]}{first[1]}"
    return "tagline.svg", (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(static)}" font-family="{FONT}">\n'
                           f'  <title>{escape(static)}</title>\n'
                           f'  <defs><linearGradient id="tb" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{NAVY_DEEP}"/><stop offset=".5" stop-color="{NAVY}"/><stop offset="1" stop-color="{NAVY_DEEP}"/></linearGradient>'
                           f'<linearGradient id="tr" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#ffc21a" stop-opacity=".9"/><stop offset=".5" stop-color="#2d7ff9" stop-opacity=".4"/><stop offset="1" stop-color="#19c3ff" stop-opacity=".9"/></linearGradient></defs>\n'
                           f'  <rect width="{w}" height="{h}" rx="32" fill="url(#tb)"/>\n'
                           f'  <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="31" fill="none" stroke="url(#tr)" stroke-width="1.5"/>\n  '
                           + "\n  ".join(texts) + "\n</svg>\n")


def divider():
    return "divider.svg", ('<svg xmlns="http://www.w3.org/2000/svg" width="1112" height="6" viewBox="0 0 1112 6" role="presentation">\n'
                           '  <defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#ffc21a" stop-opacity="0"/><stop offset=".2" stop-color="#ffc21a"/><stop offset=".5" stop-color="#2d7ff9"/><stop offset=".8" stop-color="#19c3ff"/><stop offset="1" stop-color="#19c3ff" stop-opacity="0"/></linearGradient></defs>\n'
                           '  <rect y="2" width="1112" height="2" rx="1" fill="url(#g)"/>\n</svg>\n')


def main():
    OUT.mkdir(exist_ok=True)
    files = [project_card(i, p) for i, p in enumerate(PROJECTS)] + [featured_card(), tagline(), divider()]
    for name, content in files:
        (OUT / name).write_text(content, encoding="utf-8", newline="\n")
        print("wrote", name)


if __name__ == "__main__":
    main()
