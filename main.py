#!/usr/bin/env python3
"""Write the late excuse to /output/entry.txt (stdlib only)."""
import os

LINE = "Sorry I'm late — my GPS said 'recalculating' with such confidence I assumed it had found a better life for us."


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except PermissionError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
