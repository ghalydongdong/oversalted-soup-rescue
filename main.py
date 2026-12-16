#!/usr/bin/env python3
"""Save the Oversalted Soup."""
from pathlib import Path

TEXT = '1. Ladle one third of the broth into a jug; freeze it as seasoning for another pot.\n2. Replace it with the same volume of hot water or unsalted stock.\n3. Add 400 g diced potato and 200 g carrot; simmer 12 minutes until tender.\n4. Stir in 1 teaspoon lemon juice and 1 tablespoon olive oil or cream; taste.\n5. Still sharp? Swap another 250 ml broth for water, simmer 3 minutes, taste again. Done in about 20 minutes.\nWhy it works: dilution cuts the salt concentration, while unsalted vegetables, fat and acid rebalance every spoonful.'


def emit() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    emit()
