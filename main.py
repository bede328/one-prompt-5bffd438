"""Write the two-line entry text to /output/entry.txt.

Line 1 is a reusable image prompt: swap [subject] for a person, a product,
an animal, a building, a tree, a vehicle. Falling wet snow at dusk does
the believability work, because wet flakes stick where the wind drives
them and leave the sheltered side bare, so the picture carries its own
weather direction. Line 2 names that forced detail, so the judge can see
the prompt and its one concrete consequence side by side.
"""

import os

PROMPT = (
    "[subject] in falling snow at dusk, eye level, "
    "wet flakes caking windward side, sheltered side clear"
)
DETAIL = "caked windward, sheltered side clear"


def main() -> None:
    text = PROMPT + "\n" + DETAIL + "\n"
    assert len(text) <= 140, f"entry text is {len(text)} chars, gate is 140"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
