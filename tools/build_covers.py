#!/usr/bin/env python3 -I
"""Cover images for the system cards: public/covers/<code>.svg (KZ, 02-12-26).
A line-art ridge with 1 peak per building block (capped at 24 so dense items stay calm; items with no stated count get 8), drawn in the
item's Registry accent with its Registry icon. Brand-neutral: no background fill, so each site's card surface shows
through. A hand-made public/covers/<code>.webp overrides the SVG (build_feed.py picks it). Each SVG stays under 6 KB.
Usage: python3 -I tools/build_covers.py"""
import hashlib, json, pathlib, sys
from xml.sax.saxutils import escape

ROOT = pathlib.Path(__file__).resolve().parents[1]
W, H, LIMIT = 640, 360, 6144


def rng(seed):
    """Deterministic 0..1 stream from the code, so a cover never changes between builds."""
    n = 0
    while True:
        for b in hashlib.sha256(f"{seed}:{n}".encode()).digest():
            yield b / 255
        n += 1


def ridge(code, peaks, base, amp, layer):
    r = rng(f"{code}:{layer}")
    xs = [round(i * W / (peaks + 1)) for i in range(peaks + 2)]
    pts = [(0, base)]
    for x in xs[1:-1]:
        pts.append((x, round(base - amp * (0.35 + 0.65 * next(r)))))
    pts.append((W, base))
    return pts


def svg(item, card):
    code, accent = item["code"], card["accent"]
    n = item["building_blocks"] or 8
    peaks = max(3, min(int(n), 24))
    back = ridge(code, max(3, peaks // 2), 270, 120, "b")
    mid = ridge(code, max(3, peaks * 2 // 3), 290, 110, "m")
    front = ridge(code, peaks, 310, 130, "f")
    poly = lambda p: " ".join(f"{x},{y}" for x, y in p)
    dots = "".join(f'<circle cx="{x}" cy="{y}" r="2.5"/>' for x, y in front[1:-1]) if peaks <= 60 else ""
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" aria-hidden="true">'  # decorative; no names, so every site's text rules hold
        f'<g fill="none" stroke="{accent}" stroke-linejoin="round" stroke-linecap="round">'
        f'<polyline points="{poly(back)}" stroke-width="1" opacity=".28"/>'
        f'<polyline points="{poly(mid)}" stroke-width="1.25" opacity=".5"/>'
        f'<polyline points="{poly(front)}" stroke-width="2"/>'
        f'<line x1="0" y1="330" x2="{W}" y2="330" stroke-width="1" opacity=".4"/></g>'
        f'<g fill="{accent}">{dots}</g>'
        f'<circle cx="64" cy="64" r="34" fill="none" stroke="{accent}" stroke-width="2"/>'
        f'<text x="64" y="66" font-size="34" text-anchor="middle" dominant-baseline="middle">{escape(item["icon"])}</text>'
        f'<text x="{W - 32}" y="56" font-family="ui-monospace,Menlo,monospace" font-size="18" text-anchor="end" fill="{accent}">{code}</text>'
        "</svg>\n"
    )


def main():
    items = json.loads((ROOT / "content/catalogue.json").read_text(encoding="utf-8"))["items"]
    cards = json.loads((ROOT / "content/cards.json").read_text(encoding="utf-8"))["items"]
    out = ROOT / "public/covers"
    out.mkdir(parents=True, exist_ok=True)
    big = []
    for i in items:
        data = svg(i, cards[i["code"]])
        (out / f"{i['code']}.svg").write_text(data, encoding="utf-8")
        if len(data.encode()) >= LIMIT:
            big.append((i["code"], len(data.encode())))
    sizes = [len((out / f"{i['code']}.svg").read_bytes()) for i in items]
    print("covers", len(items), "| largest", max(sizes), "bytes | over 6 KB:", big or "none")
    return 1 if big else 0


if __name__ == "__main__":
    sys.exit(main())
