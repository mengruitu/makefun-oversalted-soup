import os
from pathlib import Path


PLAN = """Minutes 0–5: Boil a kettle of water. From a full 4-quart pot, ladle 5 cups of broth through a sieve into a bowl. Return the vegetables to the pot. Stir in 2 cups of boiling water.

Minutes 5–15: Drain and rinse one 15-ounce can of no-salt-added white beans. Mash half with a fork to thicken the broth. Add all the beans and 1 cup of plain frozen sweet corn. Cover and simmer for 8 minutes.

Minutes 15–20: Cool a spoonful and taste. Still salty? Replace 1 cup of broth with boiling water. Stir, taste and repeat as needed.

Off heat, stir in 2 tablespoons of olive oil and 2 teaspoons of lemon juice. Serve with chopped parsley and unsalted toast."""


def main():
    output = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output.mkdir(parents=True, exist_ok=True)
    (output / "entry.txt").write_text(PLAN, encoding="utf-8")


if __name__ == "__main__":
    main()
