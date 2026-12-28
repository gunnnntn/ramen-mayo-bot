"""Write the one-line ramen recipe entry to /output/entry.txt."""

import os

LINE = (
    "Whisk 1 tbsp Kewpie mayo and 1 egg yolk with 1 tbsp soy and chili oil, "
    "pour over 500ml simmering chicken-ginger stock, add 90g noodles boiled "
    "2 min, top with chashu, ajitama and scallions."
)


def main() -> None:
    # Gate: one line, 1-200 characters, not only white space.
    assert "\n" not in LINE and 1 <= len(LINE) <= 200 and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
