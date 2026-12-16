import os

TEXT = """Do not add sugar yet. Dilute first, taste second.

1. Ladle out 1 cup of the salty broth and set it aside; do not throw it away.
2. Add 1 cup unsalted water or unsalted stock. Simmer 3 minutes, then taste.
3. Still harsh? Repeat once: remove 1 cup, add 1 cup unsalted liquid, simmer 3 minutes.
4. Too thin now? Stir back reserved broth 2-3 tablespoons at a time until flavour returns without the salt bite.
5. Finish with 1 teaspoon lemon juice or vinegar plus fresh herbs.

Why it works: dilution lowers salt concentration instead of masking it, and the reserved broth restores depth in spoonfuls, not guesses."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
