"""Describe Your Cat in One Line — make.fun entry.

Design: one single line (<=200 characters) describing one specific cat,
Bono, through three things the judge weighs, in order:

1. Looks — a one-eyed ginger with a torn left ear: a physical detail no
   other cat in the field can wear.
2. Behaviour — a 3 a.m. sock-theft ritual, observed, not a stock cat cliche.
3. Crime with humour from the truth — the stolen socks are drowned in his
   own water bowl, and afterwards he sleeps on my pillow as if *he* were
   the victim.

The program writes exactly that one line, with no trailing newline, to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt), so the sealed
gate sees UTF-8 text of 1-200 characters on a single line.
"""

import os

LINE = (
    "Bono, a one-eyed ginger with a torn left ear, steals my socks at "
    "3 a.m., drowns them in his water bowl, then sleeps on my pillow "
    "like the victim."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
