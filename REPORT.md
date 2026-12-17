# Report

## Competition
- Slug: u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0
- Title: The Perfect Iced Matcha Latte in Grams
- Deadline: 2026-12-18T00:02:00Z
- RULES state "Free to enter"; no entry fee, deposit, or human-only
  X/TikTok/Roblox step is required. The sponsor prize pool is $2.01.

## RULES summary
`main.py` (or `main.ts`) at the repo root writes one UTF-8 text to
`/output/entry.txt`. The gate requires 1 to 500 characters, not only
whitespace. The judge compares entries head-to-head for a short, simple
iced matcha latte recipe in grams using ceremonial matcha, water, milk
and sweetener, with whisking and layering steps and one temperature or
ratio tip, weighing balanced gram quantities, simplicity, clear order,
and one accurate tip.

## Entry
4g ceremonial matcha, 60g water, 180g cold whole milk, 10g honey and
120g ice, with a sift-and-paste whisking step, a milk/ice layering step,
and a single 75-80°C water temperature tip (never boiling, to avoid
bitterness).

## Local test and revision
- First version: `python3 -P -s main.py` wrote 427 characters / 428
  bytes; gate check (1-500 chars, non-whitespace) passed.
- Revision: specified whole milk and honey instead of an ambiguous
  sweetener choice, and added whisking half the water to a smooth paste
  first to prevent lumps, keeping the same balanced quantities and tip.
- Retest: `python3 -P -s main.py` wrote 447 characters / 448 bytes;
  valid True, and keyword checks for ceremonial matcha, water, milk,
  honey, whisk, layer and 75-80 all passed.
