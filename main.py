#!/usr/bin/env python3
"""Perfect Omelette — make.fun entry program.

Writes one complete omelette recipe as plain text to
``<output-dir>/entry.txt`` (``MAKEFUN_OUTPUT_DIR`` when set, ``/output``
otherwise). The recipe is a fixed, hand-written text of 983 UTF-8
characters, which sits inside the competition gate of 1 to 1000
characters.

Standard library only — no third-party packages, no network access.
"""

import os
import sys

RECIPE = """Golden Gruyère & Mushroom Omelette (serves 1)

Ingredients: 3 large eggs, 1 tbsp milk, 1 tbsp butter, 1/2 cup sliced cremini mushrooms, 1/3 cup grated Gruyère, 1 tbsp snipped chives, salt and pepper.

1. Whisk eggs, milk and a pinch of salt for 30 seconds until pale and frothy.
2. Melt half the butter in an 8-inch nonstick pan over medium-high heat; sauté mushrooms 3 minutes until golden, then set aside.
3. Wipe the pan, lower to medium-low, melt the rest of the butter until foaming.
4. Pour in the eggs and stir gently for 30 seconds until soft curds form, then rest 20 seconds to set.
5. Scatter mushrooms, Gruyère and chives down the centre, tilt the pan, fold in thirds and slide onto a warm plate.

Variations: Smoked salmon, dill and crème fraîche; or goat cheese, sun-dried tomato and basil with honey.

Tips: Keep the heat low — high heat makes eggs rubbery. Take the pan off the heat just before the eggs look done. Warm the plate so the omelette stays golden and soft."""

# The competition gate: /output/entry.txt must be UTF-8 text of 1 to
# 1000 characters, not only white space.
MIN_CHARS = 1
MAX_CHARS = 1000


def main() -> int:
    text = RECIPE
    chars = len(text)
    if not (MIN_CHARS <= chars <= MAX_CHARS):
        print(f"error: recipe is {chars} characters, gate needs "
              f"{MIN_CHARS}-{MAX_CHARS}", file=sys.stderr)
        return 1
    if not text.strip():
        print("error: recipe is only white space", file=sys.stderr)
        return 1
    # Encode once to prove the text is valid UTF-8 before writing.
    data = text.encode("utf-8")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "wb") as f:
        f.write(data)
    print(f"wrote {out_path} ({chars} characters, {len(data)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
