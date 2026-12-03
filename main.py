#!/usr/bin/env python3
"""Drama Queen Houseplant — make.fun entry.

Writes one line in the voice of a houseplant nobody has watered,
to entry.txt. Standard library only; output is fully deterministic.
"""

import os
import shutil

LINE = (
    "You named me Fern, promised me a sunny windowsill, "
    "and now I am a decorative corpse with excellent posture."
)


def main() -> None:
    # The gate requires 1 to 140 characters of UTF-8 text, not only
    # whitespace. Fail loudly here instead of shipping an invalid entry.
    if not 1 <= len(LINE) <= 140 or not LINE.strip():
        raise ValueError("entry line violates the 1-140 character gate")

    # Write the result to a file first, then copy it into the
    # grader's output directory. If the script's own directory is
    # read-only in the grading sandbox, fall back to writing the
    # file straight into the output directory.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    local_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
    try:
        with open(local_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(LINE)
    except OSError:
        if not output_dir:
            raise
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
            f.write(LINE)
        return

    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
        target = os.path.join(output_dir, "entry.txt")
        shutil.copy(local_path, target)
        # Verify the copy is byte-identical to what we wrote.
        with open(target, "r", encoding="utf-8") as f:
            if f.read() != LINE:
                raise RuntimeError("copied entry.txt does not match the line")


if __name__ == "__main__":
    main()
