#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI.

Writes a single line (at most 200 characters): an honest, checkable
prediction about Bitcoin and AI agents in 2027.
"""
import os

LINE = "My best guess: by end-2027 AI agents will settle more Bitcoin than retail traders — mostly sub-$10 micropayments — and at least one agent will lose six figures to a prompt-injection theft."

OUTPUT_DIR = os.environ.get("OUTPUT_DIR", "/output")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
