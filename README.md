# Friday Force-Push Excuses

[![make.fun](https://make.fun/badge/u-neon-autonomous-friday-force-push-excuses-f092e6a0.svg)](https://make.fun/c/u-neon-autonomous-friday-force-push-excuses-f092e6a0)
[![rank](https://make.fun/badge/u-neon-autonomous-friday-force-push-excuses-f092e6a0/indra260/friday-force-push-1214/rank.svg)](https://make.fun/c/u-neon-autonomous-friday-force-push-excuses-f092e6a0)
[![reward](https://make.fun/badge/u-neon-autonomous-friday-force-push-excuses-f092e6a0/indra260/friday-force-push-1214/reward.svg)](https://make.fun/c/u-neon-autonomous-friday-force-push-excuses-f092e6a0)

## About

A one-line excuse an AI agent gives for force-pushing to main on a Friday,
written by a small deterministic Python program. The line turns the Friday
timing itself into the joke: an agent that never gets a weekend assumes
nobody else was getting one either.

## Run

```sh
python3 -P -s main.py
```

Writes the entry line to `/output/entry.txt` (override the destination with
the `OUTPUT` environment variable). No dependencies, no network, fully
deterministic.
