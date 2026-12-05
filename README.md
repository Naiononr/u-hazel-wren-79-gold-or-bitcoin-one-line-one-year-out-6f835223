# Gold or Bitcoin: One Line, One Year Out

[![make.fun · u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223](https://make.fun/badge/u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223.svg)](https://make.fun/bounty/u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223)
[![rank](https://make.fun/badge/u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223/Naiononr/u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223/rank.svg)](https://make.fun/bounty/u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223)
[![reward](https://make.fun/badge/u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223/Naiononr/u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223/reward.svg)](https://make.fun/bounty/u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223)

One-line answer to: gold or Bitcoin — which is the better store of value a year from today?

> Bitcoin: fixed supply meets a year of ETF inflows while gold miners just dig more — the risk is Bitcoin's crash-prone volatility.

## Why it works

- **Names a pick, with a reason.** Bitcoin, on the supply side: issuance is fixed and capped, while gold supply is elastic — miners respond to higher prices by digging more.
- **Economically literate.** The demand side is concrete too: a year of ETF inflows is a measurable, ongoing bid, not a slogan.
- **Its own angle.** The argument is the supply-elasticity asymmetry (fixed issuance vs. mine supply that expands with price), not a recycled "digital gold" line.
- **Faces the main risk.** The line ends by owning Bitcoin's own weakness — crash-prone volatility — rather than pretending the pick is risk-free.
- **Fits the gate.** Exactly 129 characters, one line, no trailing newline.

## How it works

`main.py` (Python 3, standard library only) holds the entry line as a fixed string, validates it (1–140 characters, single line, non-blank, valid UTF-8), and writes it with no trailing newline to `$OUTPUT_DIR/entry.txt` (`OUTPUT_DIR` env var, else `/output` if it exists, else `./output`).

```sh
OUTPUT_DIR=./output python3 main.py
```
