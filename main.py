"""Indonesia in One Line — make.fun entry.

Writes exactly one line of plain text (at most 280 characters) promoting
Indonesia to the world to $MAKEFUN_OUTPUT_DIR/entry.txt (falling back to
/output/entry.txt). Python standard library only; deterministic; no network;
writes nothing else anywhere.
"""

import os

LINE = (
    "Wake in a Bali jungle villa to roosters and temple bells, "
    "eat rendang off a banana leaf for lunch, then watch the sun sink "
    "into the sea at Uluwatu \u2014 Indonesia isn't a holiday, it's "
    "the life you've been dreaming of. Book the ticket."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
