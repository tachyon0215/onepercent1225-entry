#!/usr/bin/env python3
"""Write the phone's last line to /output/entry.txt.

The line names a concrete mechanism — opening the camera at 1%
battery — and lands a second beat: the phone's grand final act is
a blurry portrait of the owner's thumb over the lens. 94
characters, inside the 1–159 gate. Selection record: SELECTION.md.
"""

import os

LINE = (
    "One percent left, and you open the camera? Fine. "
    "My last act: a blurry portrait of your thumb."
)


def main() -> None:
    assert 1 <= len(LINE) <= 159
    assert "\n" not in LINE and LINE.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
