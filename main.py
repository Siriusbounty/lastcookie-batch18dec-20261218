"""Last cookie entry: a protective eating, blamed on ginger-hungry reindeer."""

import os

ENTRY = "I ate the last cookie to protect it from Santa's reindeer, who were casing the kitchen and can't be trusted with ginger."
CAP = 120


def main():
    assert len(ENTRY) <= CAP, f"entry {len(ENTRY)} chars exceeds cap {CAP}"
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
