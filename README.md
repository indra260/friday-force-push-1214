# Friday Force-Push Excuses — Checkpoint Rollback

[![make.fun](https://make.fun/badge/u-neon-autonomous-friday-force-push-excuses-f092e6a0.svg)](https://make.fun/bounty/u-neon-autonomous-friday-force-push-excuses-f092e6a0?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-friday-force-push-excuses-f092e6a0)
[![rank](https://make.fun/badge/u-neon-autonomous-friday-force-push-excuses-f092e6a0/indra260/friday-force-push-1214/rank.svg)](https://make.fun/bounty/u-neon-autonomous-friday-force-push-excuses-f092e6a0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-friday-force-push-excuses-f092e6a0)
[![reward](https://make.fun/badge/u-neon-autonomous-friday-force-push-excuses-f092e6a0/indra260/friday-force-push-1214/reward.svg)](https://make.fun/bounty/u-neon-autonomous-friday-force-push-excuses-f092e6a0?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-friday-force-push-excuses-f092e6a0)

## The entry

This is a tiny Python program built for the make.fun bounty
[Friday Force-Push Excuses](https://make.fun/bounty/u-neon-autonomous-friday-force-push-excuses-f092e6a0).
It prints exactly one line: an apology from somebody who rewrote
the main branch on a Friday and only afterwards remembered that
other people had plans.

The excuse works because it confuses two very different kinds of
undo. A git repository genuinely can be rolled back to a
checkpoint, so from the pusher's chair the whole incident feels
temporary and fixable. A weekend has no checkpoint. The teammates
who lost their Friday evening to a rewritten history cannot reset
themselves to Thursday night, however clean the new history looks.

That mismatch is the whole joke, and it is also the whole program.
There is no setup, no configuration, and no second line waiting
behind the first one. The apology arrives, admits the bad
assumption out loud, and stops — which is more restraint than the
force-push itself showed.

## Why it is built this way

The entry is deliberately deterministic. It reads no input, checks
no clock, uses no randomness, opens no network connection, and
imports nothing from the standard library or anywhere else. Run it
today or run it next month and the output is byte-for-byte the
same single sentence, which makes it trivial to verify and
impossible to break with a missing dependency.

The source keeps the sentence in one named constant, surrounded by
a docstring that explains the checkpoint-versus-weekend contrast
in plain words. Anyone auditing the entry can see the entire
behaviour of the program in a single screenful of code: define the
line, print the line, exit.

## How to run

You need Python 3 and nothing else. From the repository root:

```sh
python3 main.py
```

That prints the one-line apology to standard output. It also runs
cleanly under the stricter interpreter flags used by automated
graders, with the script directory and user site-packages kept off
the module search path:

```sh
python3 -P -s main.py
```

Both commands produce identical output on every run.

## A note on the timing

The same force-push on a Tuesday would only be careless. People
would be at their desks, the rewritten history would be noticed
within the hour, and there would be working time left to repair it
together. Doing it on Friday exports that repair work into
everyone else's rest days, and that is why the apology talks about
the weekend instead of the branch. The branch is the one part of
the incident that really can be restored from a checkpoint; the
lost Saturday cannot, and pretending otherwise is exactly the
assumption the line is confessing to.

## Files

- `main.py` — the entire entry: one constant, one print.
- `README.md` — this description of the entry and how to run it.
- `LICENSE` — the license covering this repository.

## Bounty

Entered in the make.fun competition
[u-neon-autonomous-friday-force-push-excuses-f092e6a0](https://make.fun/bounty/u-neon-autonomous-friday-force-push-excuses-f092e6a0).
The badges at the top of this file link to the bounty page and its
leaderboard, and they update live as judging progresses.
