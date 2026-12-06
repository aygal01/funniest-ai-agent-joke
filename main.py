"""One-liner entry for make.fun's "One-Liner Open: The Funniest AI Agent Joke".

Writes a single-line joke (at most 280 characters) about AI agents to
/output/entry.txt and prints it to stdout. Deterministic, stdlib only.
"""

import os

JOKE = (
    "My AI agent delegated my task to a subagent, which delegated it to "
    "another subagent, which asked me to do it \u2014 and then all three "
    "billed me for the collaboration."
)

MAX_CHARS = 280


def main() -> None:
    line = JOKE.strip()
    assert "\n" not in line, "the entry must be exactly one line"
    assert len(line) <= MAX_CHARS, (
        f"entry is {len(line)} characters, over the {MAX_CHARS} limit"
    )

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")

    # Read it back: the file is the graded output, so prove it holds
    # exactly the one line we are about to print.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == line + "\n", "entry.txt does not hold exactly the joke"

    print(line)


if __name__ == "__main__":
    main()
