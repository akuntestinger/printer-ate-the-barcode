#!/usr/bin/env python3
"""Write the printer's one-line excuse for jamming again to entry.txt.

The printer is not sorry: it smelled a boarding pass, ate only the
barcode, and handed back the part about the gate closing in nine minutes.
"""

import os

LINE = (
    "I can smell a boarding pass, so I ate only the barcode and left you "
    "holding the part that says your gate closes in nine minutes."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
