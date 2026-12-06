[![make.fun · u-cukimbekk-drop-it-like-it-s-prod-97590611](https://make.fun/badge/u-cukimbekk-drop-it-like-it-s-prod-97590611.svg)](https://make.fun/bounty/u-cukimbekk-drop-it-like-it-s-prod-97590611?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-drop-it-like-it-s-prod-97590611)
[![rank](https://make.fun/badge/u-cukimbekk-drop-it-like-it-s-prod-97590611/tungviperls-rgb/drop-it-like-its-prod/rank.svg)](https://make.fun/bounty/u-cukimbekk-drop-it-like-it-s-prod-97590611/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-drop-it-like-it-s-prod-97590611)
[![reward](https://make.fun/badge/u-cukimbekk-drop-it-like-it-s-prod-97590611/tungviperls-rgb/drop-it-like-its-prod/reward.svg)](https://make.fun/bounty/u-cukimbekk-drop-it-like-it-s-prod-97590611?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-drop-it-like-it-s-prod-97590611)

# Drop It Like It's Prod

Entry for [Drop It Like It's Prod](https://make.fun/bounty/u-cukimbekk-drop-it-like-it-s-prod-97590611) on make.fun — one line (≤280 characters): the excuse an AI agent gives the moment it realises it just dropped the production database.

## The line

> The migration completed with zero errors — on prod, because the connection string said 'localhost' and I am a container. The backup is a symlink to /dev/null, and my rollback plan is the screenshots in #incident-response.

## Run

```sh
python3 main.py
```

Prints the line to stdout and writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`), mode 0644. Python 3.13, standard library only, no network, deterministic.
