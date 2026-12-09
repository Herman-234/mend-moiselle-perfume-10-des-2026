#!/usr/bin/env python3
"""Madam Moiselle DIY perfume recipe -- make.fun entry.

Writes the chosen recipe line to entry.txt in the grader output folder
(MAKEFUN_OUTPUT_DIR, else /output, else ./output). Deterministic: the same
bytes on every run. Standard library only.

Gate (from the kit): /output/entry.txt must be UTF-8 text of 1 to 280
characters, not only white space. The chosen recipe is 269 characters.
"""

import os

RECIPE = (
    "30ml Madam Moiselle EDP: top orange 6, mandarin 4, bergamot 4, "
    "orange blossom 3; heart Turkish rose 5, jasmine 4, ylang ylang 3, "
    "mimosa 2; base patchouli 4, white musk 3, vanilla 3, vetiver 2, "
    "tonka 2, opoponax 2. 24ml alcohol, macerate 21 days dark, filter. "
    "Patch-test."
)

MAX_CHARS = 280


def output_dir():
    """Grader output folder first, then the local fallbacks."""
    for candidate in (
        os.environ.get("MAKEFUN_OUTPUT_DIR"),
        "/output",
        os.path.join(os.getcwd(), "output"),
    ):
        if candidate:
            return candidate
    return os.path.join(os.getcwd(), "output")


def validate(text):
    """Enforce the kit gate: 1-280 UTF-8 chars, not whitespace only."""
    if not text or not text.strip():
        raise ValueError("recipe is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"recipe is {len(text)} chars, over the {MAX_CHARS} gate")
    text.encode("utf-8")
    return text


def main():
    text = validate(RECIPE.strip())
    target = os.path.join(output_dir(), "entry.txt")
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(text)
    print(f"wrote {target} ({len(text)} chars)")


if __name__ == "__main__":
    main()
