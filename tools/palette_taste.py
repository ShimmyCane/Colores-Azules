#!/usr/bin/env python3
"""Keep a log of palette and pair choices, and print what they have in common.

  python3 tools/palette_taste.py colores-azules-data.json
The input is the page's "Export my data" file (settings, What I like).
Writes private/palette_log.csv and private/pair_log.csv (private/ is never committed)
and prints keep rates and the differences between kept and passed palettes.
"""
import colorsys
import csv
import json
import os
import sys

LIKED = {"keep", "heart", "champion", "duel"}


def hls(hex_):
    return colorsys.rgb_to_hls(*[int(hex_[i:i + 2], 16) / 255 for i in (1, 3, 5)])


def main(path):
    with open(path) as f:
        events = json.load(f)["events"]
    palettes, pairs = {}, []
    for e in events:
        if e["type"] == "both" and e.get("family") != "palette":
            pairs.append([e.get("t"), e.get("family", "blue"), e["hex"], e.get("other")])
        if e.get("family") != "palette" or not e.get("pid"):
            continue
        p = palettes.setdefault(e["pid"], {"id": e["pid"], "first_seen": e.get("t"), "liked": 0, "wins": 0,
                                           "harmony": e.get("harmony"), "style": e.get("style"), "hexes": e.get("palette")})
        p["hexes"] = p["hexes"] or e.get("palette")
        p["liked"] |= e["type"] in LIKED
        p["wins"] += e["type"] in ("duel", "champion")
    rows = [p for p in palettes.values() if p["hexes"]]
    for p in rows:
        values = [hls(h) for h in p["hexes"]]
        p["lightness"] = round(sum(v[1] for v in values) / len(values), 3)
        p["saturation"] = round(sum(v[2] for v in values) / len(values), 3)
        p["range"] = round(max(v[1] for v in values) - min(v[1] for v in values), 3)
        p["hexes"] = " ".join(p["hexes"])
    here = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "private")
    os.makedirs(here, exist_ok=True)
    fields = ["id", "first_seen", "liked", "wins", "harmony", "style", "lightness", "saturation", "range", "hexes"]
    with open(os.path.join(here, "palette_log.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fields)
        w.writeheader()
        w.writerows(rows)
    with open(os.path.join(here, "pair_log.csv"), "w", newline="") as f:
        csv.writer(f).writerows([["time", "family", "first", "second"]] + pairs)
    print(len(rows), "palettes,", sum(p["liked"] for p in rows), "liked;", len(pairs), "pairs")
    for field in ("style", "harmony"):
        for name in sorted({str(p[field]) for p in rows}):
            g = [p for p in rows if str(p[field]) == name]
            print(f"{field:8s} {name:20s} {sum(p['liked'] for p in g)} of {len(g)}")
    for field in ("lightness", "saturation", "range"):
        a = [p[field] for p in rows if p["liked"]]
        b = [p[field] for p in rows if not p["liked"]]
        if a and b:
            print(f"{field:10s} liked {sum(a) / len(a):.2f}  passed {sum(b) / len(b):.2f}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
