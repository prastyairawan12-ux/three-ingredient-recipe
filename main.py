#!/usr/bin/env python3
"""Entry writer for the make.fun bounty
"The 3-Ingredient Home Recipe That Tastes Expensive".

Running this script deterministically writes the single entry line,
followed by one trailing newline, to /output/entry.txt as UTF-8 with
mode 0644, then reads it back to verify the write. Standard library
only; no network access and no randomness.
"""

import os
import stat

# The exact entry line (158 characters, within the 1-160 gate),
# including the em dash before "Tokyo-bistro".
ENTRY = (
    "200g spaghetti, 2 tbsp white miso, 50g butter: brown the butter, "
    "whisk in miso and a ladle of pasta water, toss until glossy "
    "— Tokyo-bistro rich, ramen-cheap."
)
OUTPUT_PATH = "/output/entry.txt"


def write_entry(path=OUTPUT_PATH):
    """Write ENTRY plus a trailing newline to *path* and verify it."""
    if not 1 <= len(ENTRY) <= 160:
        raise ValueError(f"entry length {len(ENTRY)} outside 1-160 gate")
    expected = ENTRY + "\n"

    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)

    # Write directly (no temp-file rename) so the file is created with
    # ordinary permissions, then set 0644 explicitly regardless of umask.
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(expected)
    os.chmod(path, 0o644)

    # Verify: exact content round-trips and the mode is 0644.
    with open(path, "r", encoding="utf-8", newline="") as handle:
        actual = handle.read()
    assert actual == expected, "entry.txt content mismatch after write"
    mode = stat.S_IMODE(os.stat(path).st_mode)
    assert mode == 0o644, f"entry.txt mode {mode:04o}, expected 0644"
    return path


def main():
    write_entry()


if __name__ == "__main__":
    main()
