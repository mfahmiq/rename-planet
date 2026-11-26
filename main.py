"""Write the rename-the-planet entry to $MAKEFUN_OUTPUT_DIR/entry.txt.

The entry is a fixed string: the funniest one-line rename of a solar-system
planet, Mercury as 'The Intern', with the why in the same breath.
No network, no file reads, no secrets -- the program's only job is to
deliver the entry byte-identically.
"""

import os

ENTRY = "Mercury is now 'The Intern' — closest to the boss, does a full year in 88 days, and still gets no respect or atmosphere."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
