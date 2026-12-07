"""Write one GPS line for make.fun's The GPS Has No Idea Where You Are.

The entry is a single line of dialogue spoken by a GPS unit to a driver
who is completely lost. Standard library only.
"""

import os

ENTRY = "You have arrived at your destination. It is a cornfield, 37 miles from your house, and I have never been happier."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
