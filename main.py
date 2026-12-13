import os

# Wizard apology note entry: writes the entry text to entry.txt.
# Version v4.

ENTRY = "Dear Rosemary, Forgive the translation spell. I wanted to hear the garden; I did not expect you to repeat, in my own voice, everything I said about the neighbours. You were only quoting. I've lifted the charm, apologised to Mrs. Hart myself, and moved you out of earshot of my worst opinions. You kept my secrets better than I did. —Your sorry wizard"

assert 1 <= len(ENTRY) <= 500, len(ENTRY)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
