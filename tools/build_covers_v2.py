"""Covers v2 (KZ, 02-12-26; layout v1.2 03-12-26: IN top left, big centre, OUT bottom right, L arrows): a picture of what the system does, not an abstract graph.
Scene, 640x360: what comes IN (left chips) -> the system with its steps (centre tile, accent colour, kind pictogram)
-> what comes OUT (right chips); a bottom strip says where it sits ("Inside OS-009"). Data: content/cards.json `flow`.
Brand-neutral: never the system's name, aria-hidden, no script, no external refs, each file < 8 KB, deterministic.
Run: python3 -I tools/build_covers_v2.py      (build_covers.py, the v1 ridge covers, stays as the old version)"""
import json
import re
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "public/covers"
FONT = "system-ui,-apple-system,'Segoe UI',Roboto,sans-serif"
INK = "#1A1A1A"
BANNED = re.compile(r"\d\s?[x×]\b|\bLeap\b|\b(?!Purposelee\b)[A-Z][a-z]+lee\b", re.I)

# 20x20 stroke pictograms, shared with cl-card.js and the kamranzahid.me theme.
KIND_ICON = {
    "operating_system": '<path d="M10 2.5 17.5 6 10 9.5 2.5 6Z"/><path d="m2.5 10 7.5 3.5 7.5-3.5"/><path d="m2.5 14 7.5 3.5 7.5-3.5"/>',
    "framework": '<rect x="2.5" y="2.5" width="15" height="15" rx="1.5"/><path d="M2.5 10h15M10 2.5v15"/>',
    "model": '<circle cx="10" cy="4.5" r="2.2"/><circle cx="4.5" cy="15" r="2.2"/><circle cx="15.5" cy="15" r="2.2"/><path d="m8.9 6.5-3.3 6.5M11.1 6.5l3.3 6.5M6.7 15h6.6"/>',
}
KIND_WORD = {"operating_system": "Operating system", "framework": "Framework", "model": "Model"}


def lum(hexc: str) -> float:
    r, g, b = (int(hexc[i:i + 2], 16) / 255 for i in (1, 3, 5))
    f = lambda c: c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)


def tx(x, y, s, size, fill=INK, weight=400, anchor="start", ls=0):
    """Text at an exact size (no auto-shrink)."""
    s = str(s)
    assert not BANNED.search(s), s
    extra = f' letter-spacing="{ls}"' if ls else ""
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}"{extra}>{escape(s)}</text>'


def t(x, y, s, size=13, fill=INK, weight=400, anchor="start", ls=0):
    s = str(s)
    assert not BANNED.search(s), s
    if len(s) > 15 and size >= 15:
        size = 13 if len(s) <= 18 else 12
    extra = f' letter-spacing="{ls}"' if ls else ""
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}"{extra}>{escape(s)}</text>'


def chip(x, y, label, stroke):
    """One input/output pill; width follows the text. Returns (svg, width)."""
    n = len(label)
    size = 17 if n <= 12 else 15 if n <= 15 else 13 if n <= 18 else 12
    w = min(176, round(28 + n * 0.58 * size))
    if x < 0:  # negative x = right-align the pill to that edge
        x = -x - w
    return (f'<rect x="{x}" y="{y}" width="{w}" height="36" rx="18" fill="#FFFFFF" stroke="{stroke}" stroke-width="2.5"/>'
            + tx(x + w / 2, y + 24, label, size, anchor="middle", weight=700)), w


def head(x, y, d, colour):
    """Arrowhead at (x, y) pointing right (d='r') or down (d='d')."""
    pts = f"M{x - 9} {y - 8}l9 8-9 8" if d == "r" else f"M{x - 8} {y - 9}l8 9 8-9"
    return f'<path d="{pts}" fill="none" stroke="{colour}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>'


def cover(code: str, kind: str, accent: str, flow: dict) -> str:
    """v1.2 layout (KZ 03-12-26): IN top left -> L arrow -> big centre tile -> L arrow -> OUT bottom right.
    The top-right corner stays clear for the card's status badge."""
    on = "#FFFFFF" if lum(accent) < 0.35 else INK
    edge = accent if lum(accent) < 0.6 else INK
    steps = flow["steps"]
    assert len(steps) <= 8, (code, "max 8 steps in the tile")
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 360" width="640" height="360" aria-hidden="true" font-family="{FONT}">',
         '<rect width="640" height="360" fill="#FAF7F2"/>',
         f'<rect width="640" height="360" fill="{accent}" opacity=".07"/>']
    # IN: one row of pills at the top left, then an L arrow down and into the tile.
    p.append(t(14, 37, "IN", 12, INK, 700, ls=2))
    x = 44
    for lab in flow["in"][:3]:
        svg, w = chip(x, 12, lab, INK)
        p.append(svg)
        x += w + 10
    assert x < 470, (code, "IN row runs under the status badge")
    p.append(f'<path d="M24 52V190H58" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="6 5"/>' + head(62, 190, "r", INK))
    # Centre tile: the system and its steps, as large as the frame allows.
    p.append(f'<rect x="66" y="64" width="374" height="238" rx="18" fill="{accent}"/>')
    p.append(f'<g transform="translate(86 80) scale(1.5)" fill="none" stroke="{on}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">{KIND_ICON[kind]}</g>')
    p.append(t(124, 101, f"{len(steps)} {'stage' if kind != 'model' else 'part'}{'s' if len(steps) != 1 else ''}".upper(), 13, on, 700, ls=1.5))
    two = len(steps) > 4
    rows = (len(steps) + 1) // 2 if two else len(steps)
    step_h, size = (36, 16) if two else (42, 23)
    y0 = 122 + (172 - rows * step_h) / 2 + step_h * 0.62
    for k, s in enumerate(steps):
        col, row = (k // rows, k % rows) if two else (0, k)
        cx, y = 100 + col * 172, y0 + row * step_h
        p.append(f'<circle cx="{cx}" cy="{y - 6:.0f}" r="13" fill="none" stroke="{on}" stroke-width="2"/>')
        p.append(t(cx, y - 1, k + 1, 13, on, 700, "middle"))
        p.append(tx(cx + 22, y, s, size if len(s) <= 13 or two else 20, on, 700))
    # OUT: pills stacked at the bottom right, reached by an L arrow from the tile.
    outs = flow["out"][:3]
    top = 300 - len(outs) * 44 + 8
    p.append(f'<path d="M442 112H560V{top - 30}" fill="none" stroke="{edge}" stroke-width="3" stroke-dasharray="6 5"/>' + head(560, top - 26, "d", edge))
    p.append(t(628, top - 8, "OUT", 12, INK, 700, "end", ls=2))
    for k, lab in enumerate(outs):
        svg, _ = chip(-628, top + k * 44, lab, edge)
        p.append(svg)
    p.append(f'<rect y="314" width="640" height="46" fill="{INK}"/>')
    p.append(f'<g transform="translate(20 325) scale(1.2)" fill="none" stroke="#FFFFFF" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">{KIND_ICON[kind]}</g>')
    strip = KIND_WORD[kind] + (f"  ·  {flow['sits']}" if flow.get("sits") else "")
    p.append(t(54, 343, strip, 16, "#FFFFFF", 700))
    if re.fullmatch(r"(?:OS|F|M)-\d{3}", code):  # slug-keyed items have no Registry code to show
        p.append(t(620, 343, code, 15, "#FFFFFF", 700, "end", ls=1))
    p.append("</svg>")
    return "".join(p)


def main() -> int:
    cards = json.loads((ROOT / "content/cards.json").read_text())["items"]
    src = json.loads((ROOT / "content/catalogue.json").read_text())["items"] + json.loads((ROOT / "content/extra_items.json").read_text())["items"]
    feed = {i.get("code") or i["slug"]: i for i in src}
    for code, c in sorted(cards.items()):
        svg = cover(code, feed[code]["kind"], c["accent"], c["flow"])
        name = feed[code]["name"]
        assert name not in svg and len(svg.encode()) < 8192, (code, len(svg.encode()))
        (OUT / f"{code}.svg").write_text(svg)
    print("covers v2:", len(cards))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
