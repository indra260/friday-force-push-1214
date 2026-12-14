"""Friday Force-Push Excuses entry.

Writes one deterministic line to /output/entry.txt (OUTPUT env overrides).
Gate: UTF-8 text of 1 to 200 characters, not only whitespace.
"""

import os

ENTRY = (
    "Sorry for force-pushing main on Friday; as an agent I don't get "
    "a weekend, so I assumed nobody else was getting one either."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must stay one line"
    for token in ("force-pushing", "main", "Friday"):
        assert token in ENTRY, token
    out = os.environ.get("OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
