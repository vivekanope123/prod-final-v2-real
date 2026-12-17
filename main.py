"""Why the README only says it works on my machine.

The gate allows 280 characters, so there is room for an
inventory: the missing .env, the uncommitted fixes, and the
database whose name admits everything. Specifics are the joke;
a generic shrug would lose to any line with a filename in it.
"""

import os
import pathlib

MAX_CHARS = 280

INVENTORY = [
    "the .env file I swore was in the repo",
    "three uncommitted fixes",
    "a database named prod_final_v2_REAL",
]


def build_line():
    items = ", ".join(INVENTORY[:-1]) + ", and " + INVENTORY[-1]
    return (
        "It works on my machine because my machine has "
        + items
        + ". None of them are in git."
    )


def check(line):
    problems = []
    if not line.strip():
        problems.append("empty")
    if len(line) > MAX_CHARS:
        problems.append(f"over {MAX_CHARS}: {len(line)}")
    if "\n" in line:
        problems.append("not one line")
    return problems


def main():
    line = build_line()
    issues = check(line)
    assert not issues, issues
    out = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(f"wrote {len(line)} characters")
    print(line)


if __name__ == "__main__":
    main()
