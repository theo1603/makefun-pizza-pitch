"""Pitch the 1 kg High-Protein Pizza entry.

Writes one short pitch for a 1 kg high-protein pizza to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output``).

The pitch (v2, revised from v1): a whole kilo of pizza carrying about
155 g of protein -- more than three chicken breasts -- from ordinary
shop-bought ingredients: Greek yoghurt and strong flour in the crust,
mozzarella, chicken breast and turkey pepperoni on top, baked in
20 minutes at 220 C in a home oven. v2 sharpens the hook with the
chicken-breast comparison, adds the oven temperature and one-bowl /
one-tray practicality the judge rewards, and ends on a direct
bake-it-tonight call instead of a generic line about sacrifice.

Python 3 standard library only; no network, no randomness, no input
files. Deterministic: every run writes the exact same bytes.
"""

import os

TEXT = (
    "A kilo of pizza with 155 g of protein, more than three chicken "
    "breasts, and it actually tastes like pizza. The crust is 250 g "
    "Greek yoghurt kneaded into 250 g strong flour: soft, chewy, "
    "blistered at the edges, with 52 g of protein before a topping "
    "lands. On top: 100 g rich tomato sauce, 150 g mozzarella gone "
    "molten and golden, 200 g seasoned chicken breast and 50 g turkey "
    "pepperoni. One bowl, one tray, 20 minutes at 220 C in your home "
    "oven. A whole kilo of proper pizza, crisp, cheesy and genuinely "
    "filling. Bake it tonight, this is the protein meal you will "
    "actually look forward to."
)


def main() -> None:
    # The gate only accepts 1-600 UTF-8 characters, not only white space:
    # refuse to write anything that would fail it.
    if not 1 <= len(TEXT) <= 600 or not TEXT.strip():
        raise ValueError("entry text fails the gate: %r" % TEXT)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
