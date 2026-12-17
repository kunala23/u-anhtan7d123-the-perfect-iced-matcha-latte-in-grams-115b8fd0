import os

ENTRY = """Iced Matcha Latte (1 glass)
4g ceremonial matcha, 60g water, 180g cold whole milk, 10g honey, 120g ice.
1. Sift matcha into a bowl, whisk with half the water to a smooth paste, then whisk in the rest in a fast M motion for 30 seconds until lightly frothy.
2. Stir honey into milk in a tall glass, add ice, and pour matcha slowly over the ice to layer. Stir before drinking.
Tip: Use 75-80°C water, never boiling; hotter water makes matcha bitter.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
