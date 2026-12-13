"""make.fun one-line entry writer.

Writes the competition ENTRY_LINE to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output), then reads it back to verify byte-exact match.
"""

import os

ENTRY_LINE = (
    "Instructions were unclear, assembly took eighteen years, "
    "and I'm still finding mysterious aches with no corresponding parts, 2 stars.\n"
)

# Validate ENTRY_LINE: must be 1-200 characters of non-blank UTF-8 text
if not isinstance(ENTRY_LINE, str):
    raise ValueError("ENTRY_LINE must be a string")
if len(ENTRY_LINE) < 1 or len(ENTRY_LINE) > 200:
    raise ValueError("ENTRY_LINE must be 1-200 characters")
if not ENTRY_LINE.strip():
    raise ValueError("ENTRY_LINE must be non-blank text")

OUTPUT_DIR_ENV = "MAKEFUN_OUTPUT_DIR"
DEFAULT_OUTPUT_DIR = "/output"


def write_entry(output_dir: str | None = None) -> str:
    """Write ENTRY_LINE to the output directory and self-check.

    Returns the canonical path to entry.txt.

    Raises RuntimeError if the re-read does not match the expected content.
    """
    d = output_dir or os.environ.get(OUTPUT_DIR_ENV, DEFAULT_OUTPUT_DIR)
    os.makedirs(d, exist_ok=True)

    target = os.path.join(d, "entry.txt")
    with open(target, "w", encoding="utf-8") as f:
        f.write(ENTRY_LINE)

    # Read-back self-check
    with open(target, "r", encoding="utf-8") as f:
        actual = f.read()

    if actual != ENTRY_LINE:
        raise RuntimeError(
            f"Self-check failed for {target!r}:\n"
            f"  expected: {ENTRY_LINE!r}\n"
            f"  actual:   {actual!r}"
        )

    return target


def main() -> None:
    """Entry point: write entry.txt and print the canonical path."""
    target = write_entry()
    print(target)


if __name__ == "__main__":
    main()