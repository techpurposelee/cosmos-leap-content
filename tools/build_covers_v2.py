"""Covers v2 (KZ, 02-12-26): a picture of what the system does, not an abstract graph.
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


def t(x, y, s, size=13, fill=INK, weight=400, anchor="start", ls=0):
    s = str(s)
    assert not BANNED.search(s), s
    if len(s) > 15 and size >= 15:
        size = 13 if len(s) <= 18 else 12
    extra = f' letter-spacing="{ls}"' if ls else ""
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}"{extra}>{escape(s)}</text>'


def chips(x, labels, stroke, fill, head):
    n = len(labels[:3])
    y0 = 160 - (n * 50 - 10) / 2
    out = [t(x + 4, y0 - 12, head, 12, INK, 700, ls=2)]
    for k, lab in enumerate(labels[:3]):
        y = y0 + k * 50
        out.append(f'<rect x="{x}" y="{y:.0f}" width="158" height="40" rx="20" fill="{fill}" stroke="{stroke}" stroke-width="2.5"/>')
        out.append(t(x + 79, y + 26, lab, 15, anchor="middle", weight=700))
    return out


def arrow(x1, x2, colour):
    return (f'<path d="M{x1} 160H{x2 - 8}" stroke="{colour}" stroke-width="3" stroke-dasharray="6 5"/>'
            f'<path d="m{x2 - 11} 152 10 8-10 8" fill="none" stroke="{colour}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>')


def cover(code: str, kind: str, accent: str, flow: dict) -> str:
    on = "#FFFFFF" if lum(accent) < 0.35 else INK
    steps = flow["steps"]
    shown = steps if len(steps) <= 5 else steps[:4]
    tile_h = 70 + len(shown) * 30 + (26 if len(steps) > 5 else 0)
    ty = 160 - tile_h / 2
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 360" width="640" height="360" aria-hidden="true" font-family="{FONT}">',
         '<rect width="640" height="360" fill="#FAF7F2"/>',
         f'<rect width="640" height="360" fill="{accent}" opacity=".07"/>']
    p += chips(12, flow["in"], INK, "#FFFFFF", "IN")
    p.append(arrow(172, 210, INK))
    p.append(f'<rect x="212" y="{ty:.0f}" width="216" height="{tile_h:.0f}" rx="14" fill="{accent}"/>')
    p.append(f'<g transform="translate(228 {ty + 14:.0f}) scale(1.4)" fill="none" stroke="{on}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">{KIND_ICON[kind]}</g>')
    p.append(t(264, ty + 34, f"{len(steps)} {'stage' if kind != 'model' else 'part'}{'s' if len(steps) != 1 else ''}".upper(), 11, on, 700, ls=1.5))
    for k, s in enumerate(shown):
        y = ty + 72 + k * 30
        p.append(f'<circle cx="240" cy="{y - 5:.0f}" r="11" fill="none" stroke="{on}" stroke-width="1.8"/>')
        p.append(t(240, y, k + 1, 12, on, 700, "middle"))
        p.append(t(260, y, s, 16, on, 700))
    if len(steps) > 5:
        p.append(t(260, ty + 72 + len(shown) * 30, f"+ {len(steps) - 4} more", 14, on, 400))
    p.append(arrow(430, 468, accent if lum(accent) < 0.6 else INK))
    p += chips(470, flow["out"], accent if lum(accent) < 0.6 else INK, "#FFFFFF", "OUT")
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
