"""Running Late Today - entry writer.

Writes the contest entry line to /output/entry.txt.
No third-party dependencies; standard library only.
"""

import os


# The politeness chain ends with the corgi, who owes nobody a held door.
ENTRY = (
    "My neighbor held the elevator, I held it back for her dog, "
    "the dog held it for nobody. We lost 6 minutes to politeness and a corgi."
)


def main() -> None:
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
