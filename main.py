"""Kitchen perfumery Libre, solid balm mechanism.

Counting liquid landed 5567 of 7511, paid five.
This one changes format: a solid perfume balm in
a 10g tin, lavender-orange opening over jasmine
and vanilla-musk base, kitchen scales only.
Weights sum to exactly 10.00g, no alcohol, no spray.
"""

import os

TEXT = (
    "Solid Libre-style balm, 10g tin. Melt 3.50g beeswax with 4.00g "
    "jojoba oil in a bain-marie, off heat stir in 0.80g lavender oil, "
    "0.40g sweet orange oil, 0.50g jasmine absolute diluted in jojoba, "
    "0.50g vanilla oleoresin, 0.30g white musk fragrance oil. Total "
    "10.00g. Pour into tin, cool 2 hours uncovered. Apply to pulse "
    "points; patch test first, keep away from eyes, not for children. "
    "Lavender-orange opens bright, jasmine-vanilla stays warm 4-6 hours."
)


def main() -> None:
    """Emit the gated formula."""
    assert 1 <= len(TEXT) <= 800
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
