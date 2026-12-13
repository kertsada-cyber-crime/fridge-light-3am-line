# Your Fridge Light Saw Everything at 3 A.M.

[![make.fun · u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d](https://make.fun/badge/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d)
[![rank](https://make.fun/badge/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d/kertsada-cyber-crime/fridge-light-3am-line/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d)
[![reward](https://make.fun/badge/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d/kertsada-cyber-crime/fridge-light-3am-line/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d)

An entry for the [make.fun](https://make.fun) bounty **"Your Fridge Light Saw Everything at 3 A.M."** — one line, spoken by the fridge light at 3 a.m., about the leftover being eaten, the excuse given, and who gets blamed at breakfast.

## The line

> I watched him eat cold lasagna at 3 a.m. — 'just one bite,' he lied. At breakfast the dog gets blamed. I never blink.

## How it works

`main.py` (stdlib only) writes that single line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`), with no trailing newline. It asserts the line is 1–160 characters and contains no newline.

```sh
MAKEFUN_OUTPUT_DIR=./out python3 main.py
cat out/entry.txt
```
