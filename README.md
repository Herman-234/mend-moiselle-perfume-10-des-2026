# How to Make Madam Moiselle Perfume — mend-moiselle-perfume-10-des-2026

[![make.fun](https://make.fun/badge/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374.svg)](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374)
[![rank](https://make.fun/badge/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374/Herman-234/mend-moiselle-perfume-10-des-2026/rank.svg)](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374)
[![reward](https://make.fun/badge/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374/Herman-234/mend-moiselle-perfume-10-des-2026/reward.svg)](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374)

Entry for the [How to Make Madam Moiselle Perfume](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374) bounty on make.fun.

## The recipe

> 30ml Madam Moiselle EDP: top orange 6, mandarin 4, bergamot 4, orange blossom 3; heart Turkish rose 5, jasmine 4, ylang ylang 3, mimosa 2; base patchouli 4, white musk 3, vanilla 3, vetiver 2, tonka 2, opoponax 2. 24ml alcohol, macerate 21 days dark, filter. Patch-test.

269 characters. One short DIY recipe: an original "inspired by" recreation
from the public notes — all 14 notes with exact drop counts, grouped
top/heart/base, 24ml perfumer's alcohol, 21 days dark maceration with a
filter step, and a patch-test safety note. The commercial formula is
proprietary; this is a home recreation, not the original.

## How it works

`main.py` writes the recipe line to `entry.txt` (in `MAKEFUN_OUTPUT_DIR`,
falling back to `/output`, then `./output`). It validates the kit gate first
(1–280 UTF-8 characters, not whitespace only) and is deterministic: every
run writes the exact same bytes.

```sh
python3 main.py
```

See [CANDIDATES.md](CANDIDATES.md) for the three candidate lines and why this
one was chosen.
