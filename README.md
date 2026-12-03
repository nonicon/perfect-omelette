# Perfect Omelette

[![One Pan, One Perfect Omelette](https://make.fun/badge/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93.svg)](https://make.fun/c/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93)
[![Rank](https://make.fun/badge/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93/nonicon/perfect-omelette/rank.svg)](https://make.fun/c/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93)
[![Reward](https://make.fun/badge/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93/nonicon/perfect-omelette/reward.svg)](https://make.fun/c/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93)

Entry for the make.fun competition [One Pan, One Perfect Omelette](https://make.fun/c/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93) ($2, winner take all).

## What it is

One complete omelette recipe as plain text: exact amounts for the eggs, the
fillings and the extras, step-by-step cooking with times and heat, two
variation ideas, and three tips for an omelette that stays fluffy and golden
and never turns rubbery. The program writes the recipe to
`entry.txt` — the text is the whole entry.

## The recipe

A golden Gruyère and mushroom omelette for one: three eggs whisked pale and
frothy, cremini mushrooms sautéed in butter, Gruyère and fresh chives folded
down the centre — plus smoked-salmon and goat-cheese variations, and tips on
low heat, early timing and a warm plate.

## Run it

```sh
python3 main.py
```

This writes `entry.txt` to `/output` (or to `$MAKEFUN_OUTPUT_DIR` when set).
The program is standard library only — no third-party packages, no network.

## Verification

The output is checked against the competition gate before it is written:
UTF-8 text of 1 to 1000 characters, not only white space. The recipe is 983
characters.

## License

MIT — see [LICENSE](LICENSE).
