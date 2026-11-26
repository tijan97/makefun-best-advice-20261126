#!/usr/bin/env python3
"""The Best Advice I Ever Got — make.fun entry.

Writes a single sentence (at most 200 characters) about the best
advice the writer ever received to entry.txt in the output
directory the grader provides.
"""

import os

ENTRY = (
    "My grandmother told me never to borrow trouble from tomorrow, "
    "because today already charges enough interest."
)

# The sealed scorer only accepts 1–200 characters; fail loudly here
# rather than shipping an entry the gate would list with 0.
assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars, cap is 200"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
