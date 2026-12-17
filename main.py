#!/usr/bin/env python3
"""Kitchen Perfumery: An Inspired-by Libre Recipe.

Writes one short DIY perfume recipe to /output/entry.txt.
Deterministic fixed string; validates 1-800 characters and the
formula arithmetic: eleven note-oil weighings (lavender appears in
both top and heart) sum to 20g, plus 80g perfumer's alcohol = 100g
at 20%, every amount a whole gram a 1g kitchen scale can read.
"""
import os

ENTRY = """Lavender, Set Free — Libre-inspired, 100g, whole grams only
Need: 150ml dark bottle, 1g kitchen scale; fragrance oils for every note (buy oils, not flowers or peel), perfumer's alcohol.
Weigh into the bottle, base first: musk 2g, vanilla 2g, cedar 1g, ambergris 1g. Heart: lavender 3g, orange blossom 3g, jasmine 2g. Top last: lavender 2g, mandarin 2g, blackcurrant 1g, petitgrain 1g. Pour in 80g alcohol: oils 20g + 80g = 100g at 20%. Cap and shake 30 seconds.
Macerate 14 days cool and dark, shake daily; blotter-test on days 7 and 14 — ready when citrus softens into the lavender flowers. Store upright away from heat, use within six months. Too sharp? Next batch swap 1g mandarin for 1g vanilla.
Patch test: one drop on your inner arm, wait 24 hours before wearing."""

# Base (musk, vanilla, cedar, ambergris), heart (lavender, orange
# blossom, jasmine), top (lavender, mandarin, blackcurrant,
# petitgrain) — whole grams, in weighing order.
BASE_GRAMS = [2, 2, 1, 1]
HEART_GRAMS = [3, 3, 2]
TOP_GRAMS = [2, 2, 1, 1]
ALCOHOL_GRAMS = 80

NOTES = [
    "lavender", "mandarin", "blackcurrant", "petitgrain",
    "orange blossom", "jasmine", "musk", "vanilla", "cedar",
    "ambergris",
]


def validate(text):
    assert 1 <= len(text) <= 800, f"entry length {len(text)} out of range"
    assert text.strip(), "entry is whitespace only"
    lowered = text.lower()
    for note in NOTES:
        assert note in lowered, f"missing note: {note}"
    grams = BASE_GRAMS + HEART_GRAMS + TOP_GRAMS
    assert all(g == int(g) and g >= 1 for g in grams)
    oils = sum(grams)
    assert oils == 20, f"note oils sum to {oils}g, not 20g"
    total = oils + ALCOHOL_GRAMS
    assert total == 100 and oils / total == 0.20
    assert "patch test" in lowered, "missing patch-test safety note"
    assert "14 days" in text, "missing maceration time"


def main():
    text = ENTRY
    validate(text)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
