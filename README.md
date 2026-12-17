# Midnight Pantry Rescue Card

[![make.fun bounty](https://make.fun/badge/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9)
[![rank](https://make.fun/badge/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9/fynix39/midnight-pantry-rescue-card/rank.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9)
[![reward](https://make.fun/badge/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9/fynix39/midnight-pantry-rescue-card/reward.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9)

Entry for the make.fun Midnight Pantry Rescue Recipe Cards bounty.

`main.py` (Python standard library only) writes an 858-character recipe card —
midnight miso-butter spaghetti with frozen peas and chilli crisp, exact
ratios, a timed step-by-step method and one pro tip — to `entry.txt` in
`$MAKEFUN_OUTPUT_DIR` (falling back to `/output`), mode 0644.

Run it:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
cat /tmp/out/entry.txt
```

Output is deterministic: repeated runs are byte-identical.
