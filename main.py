"""The Honest Excuse: write one line to /output/entry.txt.

The line is fixed, so every run writes identical bytes.
"""

import os

# Specific and small: the daily ritual of opening the task, feeling
# guilty about it, and quietly counting that guilt as effort.
LINE = (
    "Sorry it's late: I opened it every day this week, felt guilty, "
    "and mistook that for working on it."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
