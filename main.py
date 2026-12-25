"""Write a one-line ramen recipe to /output/entry.txt.

The recipe covers, in a single sentence: a roll-boiled pork-bone broth
(the rolling boil is what turns it milky), soy-mirin tare in the bowl,
thin alkaline noodles with an exact cook time, classic toppings, and
black garlic oil as the finishing trick.
"""

import os

ENTRY = (
    "Roll-boil pork bones with ginger 6 hours for milky broth, "
    "strain over soy-mirin tare, add thin alkaline noodles (90 seconds), "
    "top with chashu, ajitama and nori, then swirl in black garlic oil."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert "\n" not in ENTRY
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
