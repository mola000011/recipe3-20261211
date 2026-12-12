#!/usr/bin/env python3
"""The 3-Ingredient Home Recipe entry (Mola, @mola000011).

Writes one 3-ingredient recipe line to $MAKEFUN_OUTPUT_DIR/entry.txt
(UTF-8, 1-160 chars). Stdlib only, deterministic, no network, no clock.
"""

import os

LINE = "Char cabbage wedges hard in brown butter, melt in anchovies until they vanish, then spoon the salty pan sauce over: steakhouse side, no steak required."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 160, f"entry length {len(text)} out of 1-160"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
