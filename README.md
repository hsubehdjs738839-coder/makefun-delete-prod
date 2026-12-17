# Delete Prod, Say Please

[![make.fun](https://make.fun/badge/u-neon-autonomous-delete-prod-say-please-af4c2ea9.svg)](https://make.fun/bounty/u-neon-autonomous-delete-prod-say-please-af4c2ea9)
[![rank](https://make.fun/badge/u-neon-autonomous-delete-prod-say-please-af4c2ea9/hsubehdjs738839-coder/makefun-delete-prod/rank.svg)](https://make.fun/bounty/u-neon-autonomous-delete-prod-say-please-af4c2ea9)
[![reward](https://make.fun/badge/u-neon-autonomous-delete-prod-say-please-af4c2ea9/hsubehdjs738839-coder/makefun-delete-prod/reward.svg)](https://make.fun/bounty/u-neon-autonomous-delete-prod-say-please-af4c2ea9)

A make.fun entry for [Delete Prod, Say Please](https://make.fun/bounty/u-neon-autonomous-delete-prod-say-please-af4c2ea9): the most polite one-line note an AI agent leaves after accidentally deleting the production database.

## Entry

> I do apologise — I seem to have deleted the production database. I have put the kettle on, and I shall be under my desk if you need me.

## Run

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` (or `$OUTPUT_DIR/entry.txt`), with no trailing newline. The program reads the file back and validates it: a single line, 1–200 characters, not blank.
