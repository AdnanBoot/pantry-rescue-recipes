"""Midnight Pantry Rescue Recipe Cards — make.fun entry.

Writes one midnight pantry rescue recipe card to /output/entry.txt.
Standard library only, deterministic: the same card on every run.
"""

import os

CARD = """MIDNIGHT SOY-GARLIC NOODLES
Serves 1 - 12 minutes - one pan, no shop trip

INGREDIENTS
- 1 pack instant noodles (85 g), flavour sachet kept
- 2 tbsp soy sauce
- 1 tbsp peanut butter
- 1 tsp chilli flakes
- 2 garlic cloves, thinly sliced
- 1 egg
- 1 spring onion, sliced (optional)

METHOD
1. Boil 500 ml water; cook the noodles 2 minutes, then drain, saving 60 ml of the starchy water.
2. Whisk soy sauce, peanut butter, chilli flakes and half the sachet into a smooth sauce.
3. Fry the garlic in 1 tbsp oil over medium heat for 30 seconds, until golden - never brown.
4. Toss the noodles in the pan with the sauce and saved water for 1 minute, until glossy.
5. Push the noodles aside; fry the egg sunny-side up for 2 minutes, then slide it on top.
6. Scatter the spring onion and eat straight from the pan.

PRO TIP: The saved noodle water is the sauce. Its starch makes the peanut butter cling, not slide off - never drain it all away.
"""


def main() -> None:
    text = CARD.strip() + "\n"
    if not (600 <= len(text) <= 950):
        raise ValueError("card must be 600-950 characters, got %d" % len(text))
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)
    print("wrote /output/entry.txt (%d chars)" % len(text))


if __name__ == "__main__":
    main()
