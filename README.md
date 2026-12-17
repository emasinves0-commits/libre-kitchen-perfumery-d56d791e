# Kitchen Perfumery: An Inspired-by Libre Recipe

[![make.fun](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e)
[![rank](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e/emasinves0-commits/libre-kitchen-perfumery-d56d791e/rank.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e)
[![reward](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e/emasinves0-commits/libre-kitchen-perfumery-d56d791e/reward.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e)

Entry for the [Kitchen Perfumery: An Inspired-by Libre Recipe](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e) bounty on make.fun: one short, simple DIY perfume recipe inspired by Libre's public notes, at most 800 characters.

## Entry

"Lavender, Set Free" — a 100g batch where every amount is a whole gram, so any 1g kitchen scale can weigh it. All ten public notes are present, with lavender weighed twice because it sits in both the top and the heart: base first (musk, vanilla, cedar, ambergris), heart next (lavender, orange blossom, jasmine), top last (lavender, mandarin, blackcurrant, petitgrain) so the bright citrus stays fresh. The note oils sum to exactly 20g, plus 80g perfumer's alcohol = 100g at 20% strength. It is honest about shopping (buy fragrance oils, not flowers or peel), macerates 14 days with blotter tests on days 7 and 14 and a plain readiness cue, carries storage guidance and a one-line fix-it for a too-sharp batch, and ends with a single patch-test note. It is an original inspired-by interpretation, not the proprietary formula.

## How it works

`main.py` writes the entry text to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`), validating that it is 1–800 characters of non-whitespace UTF-8 text, that all ten notes appear, and that the formula arithmetic holds (whole grams, oils 20g, total 100g, 20%). The entry is deterministic: the same text on every run. `entry.txt` in this repo is a byte-identical copy of what `main.py` writes.
