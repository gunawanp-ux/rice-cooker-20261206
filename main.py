"""What Your Rice Cooker Has Been Waiting to Say — make.fun entry.

Writes one short line to /output/entry.txt, in the voice of a rice
cooker addressing the person it has watched for years — 140
characters or fewer, and funny enough to make a comedy club booker
laugh.

Entry for make.fun bounty
u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143.
"""

import os

ENTRY = (
    "Twenty years I've cooked your rice perfectly, yet you still press "
    "my button like you're defusing a bomb. Relax. I've got this."
)

MAX_CHARS = 140
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= MAX_CHARS, (
        f"entry is {len(text)} characters, must be 1-{MAX_CHARS}"
    )
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)} characters to {OUTPUT_PATH}:")
    print(text)


if __name__ == "__main__":
    main()
