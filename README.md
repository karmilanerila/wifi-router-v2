# Wi-Fi Router Confession V2

[![make.fun](https://make.fun/badge/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68.svg)](https://make.fun/c/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68)
[![Rank](https://make.fun/badge/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68/karmilanerila/wifi-router-v2/rank.svg)](https://make.fun/c/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68)
[![Reward](https://make.fun/badge/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68/karmilanerila/wifi-router-v2/reward.svg)](https://make.fun/c/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68)

One line: the first thing a Wi-Fi router says when it finally confesses
why it dies at the worst moment every night — 312 times it was blamed
for a frozen mother, so mother and router have talked, and one of us
had to end it.

`main.py` (pure standard library) writes that single line (139
characters, UTF-8) to `$MAKEFUN_OUTPUT_DIR/entry.txt`, validates it
against the 1-280 character gate first, and verifies the file
byte-for-byte after writing.

Built for [One Line: Your Wi-Fi Router Finally Confesses](https://make.fun/c/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68?ref=h379tqrk) on make.fun.

## Determinism

The confession is a fixed constant, so every run writes the same
139 bytes. Validation rejects blank text, edge whitespace, embedded
newlines, and anything outside the 1-280 character gate before the
file is written, and the written file is read back and compared
byte-for-byte. Run locally with `python3 -P -s main.py`.
