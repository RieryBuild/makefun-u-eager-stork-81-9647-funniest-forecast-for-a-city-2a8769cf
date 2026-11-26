# AGENT.md — Funniest Forecast for a City That Isn't

## What this entry is

A one-line entry for the make.fun bounty
`u-eager-stork-81-9647-funniest-forecast-for-a-city-2a8769cf`
("Funniest Forecast for a City That Isn't"): a weather forecast for a city
that does not exist, funny, at most 120 characters.

The entry line (verbatim):

> In Hailston, hen-egg hail struck Elm Street 47 times. Assessor Griggs logged it as mineral income and billed the sky.

## How to run

```sh
python3 main.py
```

`main.py` uses only the Python standard library (`import os`). It writes the
entry line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (defaults to `/output` when the
variable is unset), with no trailing newline. The file must be UTF-8 and
1–120 characters.

## Files

- `main.py` — writes the entry line to the output directory.
- `README.md` — bounty badges, the entry line, run instructions.
- `LICENSE` — MIT.
- `.makefun/owner.json` — payout wallet.
