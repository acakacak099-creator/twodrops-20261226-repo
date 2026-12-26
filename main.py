#!/usr/bin/env python3
"""Two Drops Left: one passive-aggressive coffee machine note."""
import os
import stat

NOTE = (
    "Thank you for the two drops: too little for coffee, just enough to "
    "claim the pot wasn't empty — a masterclass in technically helping."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(NOTE + "\n")
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
