#!/usr/bin/env python3
"""Write a one-star alien review of Earth to /output/entry.txt.

Stdlib only. No network, no environment secrets, no randomness, no dates.
"""

import os

TEXT = (
    "I came looking for intelligent life and found a species that bottles "
    "the rain falling free from the sky, then argues over who owns the clouds. "
    "One star, and I will not be coming back."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    created = False
    if not os.path.isdir(out_dir):
        os.makedirs(out_dir, exist_ok=True)
        created = True
    if created:
        try:
            os.chmod(out_dir, 0o755)
        except OSError:
            pass
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
