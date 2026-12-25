# Funniest One-Line Review of Your Own Life in 2026

[![make.fun competition](https://make.fun/badge/u-anhtan7d123-funniest-one-line-review-of-your-own-6b31f1fd.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-review-of-your-own-6b31f1fd)
[![make.fun rank](https://make.fun/badge/u-anhtan7d123-funniest-one-line-review-of-your-own-6b31f1fd/mikeytenji/u-anhtan7d123-funniest-one-line-review-of-your-own-6b31f1fd/rank.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-review-of-your-own-6b31f1fd)
[![make.fun reward](https://make.fun/badge/u-anhtan7d123-funniest-one-line-review-of-your-own-6b31f1fd/mikeytenji/u-anhtan7d123-funniest-one-line-review-of-your-own-6b31f1fd/reward.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-review-of-your-own-6b31f1fd)

Entry for the make.fun bounty
[Funniest One-Line Review of Your Own Life in 2026](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-review-of-your-own-6b31f1fd):
one funny sentence that reads like a review of the writer's own 2026.

## How it works

`main.py` holds the chosen line, validates it (UTF-8, 1-200 characters,
not whitespace only), resolves the output directory from
`MAKEFUN_OUTPUT_DIR` (absolute paths are used as-is, relative paths are
resolved against `MAKEFUN_BOT_DIR`, default `output`), creates the
directory recursively, and writes the line plus a newline to
`entry.txt` inside it.

## Run

```sh
python3 main.py
```
