#!/usr/bin/env python3
"""Write one funny line to /output/entry.txt.

The line is an excuse for being caught at the fridge at 2 a.m.: not
eating, conducting a fridge audit, in which the leftover lasagna just
failed inspection. The one-word ending admits what the audit really
was — fork in hand, fridge light on, eating deliciously.
"""

import os

MESSAGE = (
    "I'm not eating at 2 a.m.; I'm conducting a fridge audit, and this "
    "leftover lasagna just failed inspection. Deliciously."
)


def main() -> None:
    assert 1 <= len(MESSAGE) <= 140, "line must fit the character gate"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(MESSAGE + "\n")


if __name__ == "__main__":
    main()
