"""Beginner Santal-33-inspired perfume recipe, written to /output/entry.txt.

Four candidate formulas (grams per 100 g batch) were weighed against the
brief: sandalwood must lead, iris must read powdery, leather must be
present but not harsh, and every amount must be easy to weigh at home.
The balanced candidate is rendered as the entry.
"""

import os

# Each variant: (ingredient, grams) for a 100 g batch.
VARIANTS = {
    # Balanced: sandalwood leads, iris second, leather clear but soft.
    "balanced": [
        ("Perfumer's alcohol", 79.0),
        ("Sandalwood fragrance oil", 8.0),
        ("Cedarwood oil", 3.0),
        ("Iris fragrance oil", 2.5),
        ("Leather fragrance oil", 2.0),
        ("Ambroxan, 10% in DPG", 2.0),
        ("Violet fragrance oil", 1.5),
        ("Cardamom oil", 1.0),
        ("Papyrus fragrance oil", 1.0),
    ],
    # Softer: lighter overall, sandalwood less dominant.
    "soft": [
        ("Perfumer's alcohol", 82.0),
        ("Sandalwood fragrance oil", 6.5),
        ("Cedarwood essential oil", 2.0),
        ("Iris fragrance oil", 2.0),
        ("Leather fragrance oil", 1.5),
        ("Ambroxan, 10% in DPG", 3.0),
        ("Violet fragrance oil", 1.0),
        ("Cardamom essential oil", 0.5),
        ("Papyrus fragrance oil", 1.5),
    ],
    # Leather-forward: striking, but harsh for a first batch.
    "leather": [
        ("Perfumer's alcohol", 78.0),
        ("Sandalwood fragrance oil", 7.0),
        ("Cedarwood essential oil", 3.0),
        ("Iris fragrance oil", 2.0),
        ("Leather fragrance oil", 3.5),
        ("Ambroxan, 10% in DPG", 2.5),
        ("Violet fragrance oil", 1.0),
        ("Cardamom essential oil", 1.5),
        ("Papyrus fragrance oil", 1.5),
    ],
    # Powdery: iris overtakes the sandalwood, losing the reference.
    "powdery": [
        ("Perfumer's alcohol", 80.0),
        ("Sandalwood fragrance oil", 6.0),
        ("Cedarwood essential oil", 2.0),
        ("Iris fragrance oil", 4.0),
        ("Leather fragrance oil", 1.0),
        ("Ambroxan, 10% in DPG", 3.5),
        ("Violet fragrance oil", 2.0),
        ("Cardamom essential oil", 0.5),
        ("Papyrus fragrance oil", 1.0),
    ],
}

CHOSEN = "balanced"

STEPS = """\
Total 100.0 g: creamy sandalwood, powdery iris/violet, dry cedar/papyrus, \
a cardamom spark, worn leather over ambrox.
1. Weigh all but the alcohol into a glass bottle (0.1 g scale); swirl.
2. Add alcohol slowly, cap, shake 30 seconds.
3. Macerate 3 weeks in a cool, dark cupboard, shaking every few days. \
Test on paper at week 2; cure the full 3 weeks before judging.
4. If cloudy, rest 2 days, pour through a coffee filter into a spray \
bottle, and label with the date.
Safety: patch-test first - one small spray on the inner elbow, wait 24 hours. \
Do not use if skin is red, itchy or burning; never on broken skin or near \
eyes. Flammable: keep from flame; follow each supplier's skin-safe limit."""


def render() -> str:
    rows = VARIANTS[CHOSEN]
    total = sum(grams for _, grams in rows)
    assert abs(total - 100.0) < 1e-9, total
    lines = ["Santal 33 at the Kitchen Table (100 g batch)"]
    lines += [f"{name} {grams:.1f} g" for name, grams in rows]
    lines.append(STEPS)
    text = "\n".join(lines) + "\n"
    assert 1 <= len(text) <= 1000, len(text)
    return text


def main() -> None:
    text = render()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
