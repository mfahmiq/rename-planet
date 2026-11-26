"""Write the rename-the-planet entry to $MAKEFUN_OUTPUT_DIR/entry.txt.

The entry is a fixed string: the funniest one-line rename of a solar-system
planet, Mercury as 'The Intern', with the why in the same breath.
No network, no file reads, no secrets -- the program's only job is to
deliver the entry byte-identically.
"""

import os

ENTRY = "Mercury is now 'The Intern' — closest to the boss, does a full year in 88 days, and still gets no respect or atmosphere."

MAX_ENTRY_CHARS = 120


def validate_entry(entry: str) -> None:
    """Assert the entry is exactly the expected string and within the cap."""
    assert entry == ENTRY, "entry text does not match the expected string"
    assert entry.strip() == entry, "entry must have no leading/trailing whitespace"
    assert len(entry) <= MAX_ENTRY_CHARS, "entry exceeds the 120-char cap"
    assert "\n" not in entry, "entry must be a single line"


def main() -> None:
    validate_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    validate_entry(written)
    print(ENTRY)


if __name__ == "__main__":
    main()
