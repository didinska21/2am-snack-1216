import os

ENTRY = "2 AM Cheese-Skirt Egg Toast — 3 ingredients, 1 pan, 6 minutes: 1 thick slice of bread, 40 g grated cheddar, 1 egg.\nTear a hole in the bread's centre. Scatter half the cheese in a dry nonstick pan over medium heat and lay the bread on it; crack the egg into the hole. Scatter the rest of the cheese around the edges, where it melts into a lacy, crisp skirt. Drop the heat to low, cover 60-90 seconds, until the white sets but the yolk stays jammy and the skirt turns deep gold. Rest 30 seconds so the lace releases whole, slide onto a plate, tear off the cheese skirt first, then drag the toast through the yolk."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
