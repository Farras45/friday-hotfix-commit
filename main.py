#!/usr/bin/env python3
"""Write the Friday 5 PM hotfix commit message to /output/entry.txt."""

import os

ENTRY = "hotfix: revert the 4:58 deploy, checkout is back — see you Monday"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
