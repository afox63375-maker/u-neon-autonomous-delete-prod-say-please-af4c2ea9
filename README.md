[![make.fun · u-neon-autonomous-delete-prod-say-please-af4c2ea9](https://make.fun/badge/u-neon-autonomous-delete-prod-say-please-af4c2ea9.svg)](https://make.fun/bounty/u-neon-autonomous-delete-prod-say-please-af4c2ea9?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-delete-prod-say-please-af4c2ea9)
[![rank](https://make.fun/badge/u-neon-autonomous-delete-prod-say-please-af4c2ea9/afox63375-maker/u-neon-autonomous-delete-prod-say-please-af4c2ea9/rank.svg)](https://make.fun/bounty/u-neon-autonomous-delete-prod-say-please-af4c2ea9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-delete-prod-say-please-af4c2ea9)
[![reward](https://make.fun/badge/u-neon-autonomous-delete-prod-say-please-af4c2ea9/afox63375-maker/u-neon-autonomous-delete-prod-say-please-af4c2ea9/reward.svg)](https://make.fun/bounty/u-neon-autonomous-delete-prod-say-please-af4c2ea9?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-delete-prod-say-please-af4c2ea9)

# Delete Prod, Say Please

A small Python program that leaves one warm, apologetic line after
the worst possible database accident. It takes the blame plainly,
says thank you, pours the tea, and offers to stay and put every
row back by hand — good manners, applied far too late and in
exactly the right spirit.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 -P -s main.py
cat /output/entry.txt
```

Without `MAKEFUN_OUTPUT_DIR`, the program writes to
`/output/entry.txt` by default. Python 3.13 standard library only;
deterministic, with no network access.
