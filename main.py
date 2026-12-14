"""A one-line apology for the worst-timed git habit in software.

Force-pushing the main branch on a Friday is a special kind of
optimism. The person doing it usually feels calm because, from
their side of the terminal, everything looks reversible: there is
a checkpoint, there is a reflog, there is always some earlier
commit to roll back to if the rewrite turns out to be a mistake.

The joke in this entry lives in that gap between machine time and
human time. A repository really can rewind. Point it at an older
checkpoint and the bad afternoon disappears from the history as if
it never happened. A teammate cannot do the same trick. Their
Friday evening, their Saturday plans, and the sleep they were
counting on do not come with a reset button, and no amount of
force can push a weekend back to where it started.

So the apology below borrows the language of version control and
applies it, unfairly, to people. It sounds reasonable for exactly
one second, which is roughly how long the original decision
probably sounded reasonable too.

The program is deliberately tiny and deterministic: no input, no
clock, no randomness, no network, and no imports at all. Every
run prints the same single line and exits.
"""

# The whole entry is this one sentence. It is kept as a named
# constant so the printed output is easy to audit at a glance and
# so nothing about the wording depends on runtime state.
APOLOGY = (
    "Sorry for force-pushing main on Friday — I can roll back "
    "to a checkpoint, so I assumed your weekend could too."
)


# A note on timing, since timing is the real offence here. The
# same force-push on a Tuesday morning would merely be rude: people
# are at their desks, the damage is visible, and there are working
# hours left to repair it together. Landing it on Friday exports
# the repair work into everybody else's rest days, which is why
# the apology has to mention the weekend rather than the branch.
# The branch, after all, is the one thing that can be restored.
def main() -> None:
    """Print the apology exactly once, with a trailing newline."""
    print(APOLOGY)


if __name__ == "__main__":
    main()
