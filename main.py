import os

# Wizard apology note entry: writes the entry text to entry.txt.
# Version v1.

ENTRY = "Dear Basil, I'm sorry. The growth charm was meant for the tomatoes; you were simply standing where ambition landed. Three feet in a night is a lot to ask of a herb. I've moved you to the tall window, cancelled the singing kettle, and told the cat you are now legally a colleague. Forgive me. Dinner is on me—sunlight, and the good water, not the potion rinse. —Your wizard"

assert 1 <= len(ENTRY) <= 500, len(ENTRY)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
