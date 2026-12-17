"""Midnight Pantry Rescue Recipe Card.

Writes the multi-line recipe card to /output/entry.txt in the
grader, falling back to ./output/entry.txt for a local run.
"""

import os

MAX_CHARS = 1000
MIN_CHARS = 600

# Revised to sit inside the 600-950 card range: same ratios and
# method, tighter wording so a tired cook reads it in one pass.
CARD = """3AM PEANUT-CHILI NOODLES (serves 1, 12 min)
All cupboard staples. No shop trip.

INGREDIENTS
90g spaghetti or instant noodles
2 tbsp peanut butter, 1 tbsp soy sauce
1 tsp vinegar, 1 tsp sugar or honey
1-2 tsp chili crisp or hot sauce
1/2 tsp garlic powder, 80g frozen peas
3-4 tbsp hot noodle water
1 tsp sesame oil, if you have it

METHOD
1. Boil noodles in salted water; add peas for the last 2 minutes.
2. Whisk peanut butter, soy, vinegar, sugar, chili and garlic
   powder in your eating bowl.
3. Save a mug of noodle water, drain, and tip noodles onto sauce.
4. Add hot water a spoon at a time, tossing until glossy and
   clinging to every strand.
5. Finish with sesame oil and extra chili. Eat at once.

SWAP: No peas? Use canned chickpeas or tuna, drained, warmed
through in step 4.

PRO TIP: Add the starchy water slowly — that is what turns the
peanut sauce silky instead of clumpy."""


def output_path():
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    folder = os.path.join(os.getcwd(), "output")
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, "entry.txt")


def check(card):
    """Guard the gate: a structured card of 600-1000 characters."""
    if not MIN_CHARS <= len(card) <= MAX_CHARS:
        raise ValueError(f"card is {len(card)} chars, need 600-1000")
    for section in ("INGREDIENTS", "METHOD", "PRO TIP"):
        if section not in card:
            raise ValueError(f"card is missing its {section} section")
    return card


def main():
    check(CARD)
    path = output_path()
    # Byte-exact UTF-8; only our file is chmodded, never /output.
    payload = (check(CARD) + "\n").encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(payload)
    os.chmod(path, 0o644)
    return path


if __name__ == "__main__":
    main()
