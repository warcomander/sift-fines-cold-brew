"""The 3-Minute Barista Cold Brew Concentrate Formula.

Writes one 178-character cold brew concentrate recipe to
/output/entry.txt. The recipe is built around preventing bitterness
at its source: sift the fines out before steeping, double-filter
mesh then paper, and never squeeze the grounds.
"""

import os

# 120g coffee to 600g water is an exact 1:5 concentrate ratio;
# diluted 1:2 on ice it lands at drinking strength. Sixteen hours
# sealed at 20C is the sweet spot before bitter compounds outrun
# the sugars, and sifted fines cannot keep steeping in the bottle.
RECIPE = (
    "120g coarse sea-salt coffee+600g cold water (1:5); stir 10s, "
    "seal jar 16h at 20C. Mesh, then paper, never squeeze. "
    "Dilute 1:2 on ice. Secret: sift fines first—dust steeps bitter."
)


def main() -> None:
    assert RECIPE.strip()
    assert 1 <= len(RECIPE) <= 180
    assert "\n" not in RECIPE
    assert RECIPE.endswith("bitter.")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(RECIPE)


if __name__ == "__main__":
    main()
