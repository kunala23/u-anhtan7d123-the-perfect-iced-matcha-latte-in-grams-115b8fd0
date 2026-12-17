import os
import stat

TEXT = "Iced Matcha Latte (350 ml)\n4 g ceremonial matcha, sifted\n50 g water at 75°C\n10 g honey\n180 g cold milk\n120 g ice\n\n1. Whisk matcha + water in a W motion 30 seconds, until glossy foam, no clumps.\n2. Stir honey into milk.\n3. Ice in glass, milk over ice, then matcha slowly over a spoon's back for green-on-white layers.\nTip: 75°C water, never boiling — hotter turns matcha bitter and dull. Stir before sipping."
assert 1 <= len(TEXT) <= 500


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isfile(path):
            os.remove(path)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(TEXT + "\n")
    os.chmod(target, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
