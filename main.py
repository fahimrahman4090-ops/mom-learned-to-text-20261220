"""Write the one-line entry for the make.fun mom-text bounty.

The gate accepts UTF-8 text of 1 to 120 characters, not only white
space, in /output/entry.txt. The line is a mom's first text: all caps,
dad reading over her shoulder, the obligatory "did you eat?", and the
accidental thumb photos she now needs deleted.
"""

from pathlib import Path

ENTRY = (
    "HI SWEETIE IT'S MOM, DAD SAYS THESE LETTERS ARE TOO BIG, "
    "DID YOU EAT? HOW DO I DELETE THE 14 PHOTOS OF MY THUMB"
)
MAX_CHARS = 120
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    assert ENTRY.strip(), "entry must not be only white space"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert 1 <= len(ENTRY) <= MAX_CHARS, (
        f"entry is {len(ENTRY)} characters, gate allows 1-{MAX_CHARS}"
    )

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")

    written = OUTPUT_PATH.read_text(encoding="utf-8")
    assert written == ENTRY, "read-back does not match the entry"
    assert written.strip(), "written entry must not be only white space"
    assert 1 <= len(written) <= MAX_CHARS, (
        f"written entry is {len(written)} characters, gate allows 1-{MAX_CHARS}"
    )

    print(f"Wrote {len(written)} characters to {OUTPUT_PATH}: {written}")


if __name__ == "__main__":
    main()
