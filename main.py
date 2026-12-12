"""Loading-screen tip for real life.

The joke: adulthood is a slow-loading game where bills arrive one at a
time, so the tip treats snacks as inventory, the weekend as a save point
before Monday, and sleep as a tutorial you should never skip.
"""

import os

LINE = (
    "Tip: adulthood loads one bill at a time; keep snacks in inventory, "
    "save your game before Mondays, and never skip the tutorial called sleep."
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
