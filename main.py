#!/usr/bin/env python3
"""Cat Hotel Review: One Line, No Mercy — entry 3.

Writes a single one-line cat hotel review to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

The line: turndown service leaves a mint on the pillow; the cat eats
the pillow and leaves the mint untouched — the mint is the only thing
that survives the stay. A fresh dimension (turndown service) after
entry 1's sunbeam and entry 2's spa/privacy, with the punch carried by
a single verb: the mint *survived*.
"""

import os
import stat

LINE = (
    "Turndown service left a mint on my pillow. "
    "I ate the pillow. The mint survived. One star."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
