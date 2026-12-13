"""Taste of Home: One Line, One Trick.

Writes the recipe line to entry.txt in the output directory:
- MAKEFUN_OUTPUT_DIR unset    -> ./out (relative to the repo root)
- MAKEFUN_OUTPUT_DIR relative -> resolved from the repo root
- MAKEFUN_OUTPUT_DIR absolute -> used as-is
"""

import os

LINE = (
    "Dad's Saturday grilled cheese: he buttered the outside of both slices "
    "and pressed it under the cast-iron pan until the crust shattered like "
    "glass — the cheese pull once stretched across the table."
)


def output_dir() -> str:
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR")
    repo_root = os.path.dirname(os.path.abspath(__file__))
    if not raw:
        return os.path.join(repo_root, "out")
    if os.path.isabs(raw):
        return raw
    return os.path.join(repo_root, raw)


def main() -> None:
    target = output_dir()
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
