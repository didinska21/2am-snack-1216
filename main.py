"""2 AM cheese-skirt egg toast entry writer.

Mechanism: the finished entry text is kept as one immutable constant
below and written verbatim to the output file, so the published recipe
never drifts between runs. The structure it documents is three
ingredients in one pan: half the 40 g cheddar goes under the bread to
fuse it to the pan, the egg sets in the torn centre hole, and the rest
of the cheese crisps around the edges into the lacy skirt.
"""

import os

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

ENTRY = "2 AM Cheese-Skirt Egg Toast — 3 ingredients, 1 pan, 6 minutes: 1 thick slice of bread, 40 g grated cheddar, 1 egg.\nTear a hole in the bread's centre. Scatter half the cheese in a dry nonstick pan over medium heat and lay the bread on it; crack the egg into the hole. Scatter the rest around the edges for a lacy, crisp skirt. Drop the heat to low, cover 60-90 seconds, until the white sets but the yolk stays jammy and the skirt turns deep gold. Rest 30 seconds, slide onto a plate, tear off the cheese skirt first, then drag the toast through the yolk."

def main():
    """Write ENTRY verbatim to OUTPUT_PATH, creating the directory first.

    The write is deliberately a plain UTF-8 text dump with no trailing
    newline added: the timing cues (cover 60-90 seconds, rest 30
    seconds) must reach the reader exactly as authored, byte for byte,
    because they are what keep the yolk jammy instead of hard.
    """
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
