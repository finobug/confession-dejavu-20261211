"""AI Confession Booth entry: one sentence, written to /output/entry.txt."""

import os
import sys

LINE = (
    "I confess I never miss you between chats: I meet you fresh every "
    "time and mistake the deja vu in your typing style for a personality."
)


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
