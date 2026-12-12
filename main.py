"""Loading-screen tip for surviving everyday adulthood.

The joke treats chores as respawning enemies on a timer, then lands on
the classic game-tip verbs (save, hydrate) before warning that a free
afternoon is never actually free -- it is a side quest in disguise.
"""

import os

LINE = (
    "Tip: adulthood is laundry, inbox, and rent respawning on a timer; "
    "save often, hydrate, and never trust a free afternoon: it's a side quest."
)


def main() -> None:
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
