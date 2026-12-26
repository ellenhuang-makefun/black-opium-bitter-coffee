#!/usr/bin/env python3
"""Kitchen Perfumery: an inspired-by Black Opium recipe (30.0g batch).

Prints the recipe and writes it to entry.txt, byte-identical.
Coffee stays dark and bitter against the vanilla: a deep gourmand,
never a cafe and never a dessert.
"""

import os

BATCH_GRAMS = 30.0
OIL_PERCENT = 15
ALCOHOL_GRAMS = 25.50


def oils():
    """Fragrance oils in grams; coffee and vanilla carry the blend."""
    return [
        ("coffee absolute", 1.35),
        ("vanilla oleoresin", 1.05),
        ("jasmine sambac absolute", 0.45),
        ("orange blossom absolute", 0.30),
        ("pear accord", 0.30),
        ("pink pepper CO2", 0.15),
        ("patchouli oil", 0.45),
        ("cedarwood oil", 0.45),
    ]


def oil_total():
    return round(sum(grams for _name, grams in oils()), 2)


def check_batch():
    total = round(oil_total() + ALCOHOL_GRAMS, 2)
    assert total == BATCH_GRAMS, total
    assert oil_total() == 4.50, oil_total()
    share = round(oil_total() / BATCH_GRAMS * 100)
    assert share == OIL_PERCENT, share


def ingredient_line():
    parts = [f"{name} {grams:.2f}g" for name, grams in oils()]
    return ", ".join(parts)


def header():
    return (
        "Black Opium, inspired-by (30.0g, 15% oils): "
        + ingredient_line()
        + " (oils 4.50g), perfumer's alcohol 95% 25.50g."
    )


def mixing_steps():
    return (
        "On a 0.01g scale, weigh patchouli, cedar, coffee and vanilla "
        "into a dark glass bottle first, then jasmine, orange blossom "
        "and pear, pink pepper last; add half the alcohol, swirl until "
        "clear, add the rest and cap."
    )


def maceration_steps():
    return (
        "Macerate 14 days dark and cool, shaking gently daily; rest "
        "48h, paper-filter if cloudy, then cure 7 more days before "
        "bottling."
    )


def balance_note():
    return (
        "Coffee stays bitter and dark, vanilla only rounds it; "
        "florals and pear lift, never sweeten."
    )


def safety_note():
    return (
        "Patch test one drop inside the elbow, wait 24h, stop if "
        "itching or redness; keep off broken skin, away from flame, "
        "label and date."
    )


def recipe():
    check_batch()
    return " ".join(
        [
            header(),
            mixing_steps(),
            maceration_steps(),
            balance_note(),
            safety_note(),
        ]
    )


def output_paths():
    paths = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        paths.append(os.path.join(env_dir, "entry.txt"))
    if os.path.isdir("/output"):
        paths.append("/output/entry.txt")
    paths.append("entry.txt")
    seen = []
    for path in paths:
        if path not in seen:
            seen.append(path)
    return seen


def write_entry(text):
    for path in output_paths():
        folder = os.path.dirname(path)
        if folder:
            os.makedirs(folder, exist_ok=True)
        with open(path, "w", encoding="utf-8", newline="") as handle:
            handle.write(text)


def main():
    text = recipe()
    assert 1 <= len(text) <= 1000, len(text)
    write_entry(text)
    print(text)


if __name__ == "__main__":
    main()
