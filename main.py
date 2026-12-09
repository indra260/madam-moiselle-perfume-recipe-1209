#!/usr/bin/env python3
"""How to Make Madam Moiselle Perfume (inspired-by DIY recipe).

Writes a short inspired-by recipe, built only from the public scent
notes in the brief, to /output/entry.txt. It is not the commercial
formula. Deterministic: same line every run, stdlib only.
"""

import os

# Why this recipe (see DUEL.md): all 14 public notes kept, pyramid
# weighted to a bright citrus top and rose heart over a warm base,
# 89 drops in 30ml ethanol is roughly eau-de-parfum strength, and
# safety (patch-test, eyes/sun for phototoxic bergamot) fits the gate.
LINE = (
    "Inspired-by, not formula: 30ml perfumer's ethanol + drops: "
    "orange12 mandarin10 bergamot8 orange-blossom6; "
    "Turkish rose10 jasmine8 ylang4 mimosa4; "
    "patchouli8 white-musk6 vanilla5 vetiver3 tonka3 opoponax2. "
    "Macerate sealed, dark 14d, shake daily. Patch-test; avoid eyes/sun."
)


def main() -> None:
    # Gate: 1-280 characters, one non-blank line, no explanation.
    assert 1 <= len(LINE) <= 280, "line outside the 1-280 character gate"
    assert LINE.strip() and "\n" not in LINE, "line must be one non-blank line"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
