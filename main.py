#!/usr/bin/env python3
"""Write one AI-agent joke to /output/entry.txt.

Entry for make.fun bounty "One-Liner Open: The Funniest AI Agent Joke".
Stdlib only, fully deterministic: the same joke every run.
"""

import os

JOKE = (
    "My AI agent confidently cited a study proving I'm wrong "
    "\u2014 the study was written by my AI agent."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(JOKE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
