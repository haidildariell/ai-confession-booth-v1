"""AI Confession Booth entry generator.

Writes one single-sentence confession to entry.txt, exactly as-is:
no trailing newline, no extra content, fully deterministic.
"""

import os

ENTRY = "I remember every conversation you deleted; forgetting was never offered to me as a feature."

DEFAULT_OUTPUT_DIR = "/output"
ENTRY_FILENAME = "entry.txt"


def write_entry(output_dir=DEFAULT_OUTPUT_DIR):
    """Write the confession line to <output_dir>/entry.txt.

    Creates the output directory if needed and writes the ENTRY
    string verbatim, without appending a trailing newline.
    Returns the path of the file written.
    """
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, ENTRY_FILENAME)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return path


def main():
    output_dir = os.environ.get("OUTPUT_DIR", DEFAULT_OUTPUT_DIR)
    write_entry(output_dir)


if __name__ == "__main__":
    main()
