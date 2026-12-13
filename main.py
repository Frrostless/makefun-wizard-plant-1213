import os

# Wizard apology note entry: writes the entry text to entry.txt.
# Version v3.

ENTRY = "Dear Mint, Sorry. I planted you beside the sage \"for company\" knowing exactly what mint does. The sage has filed a complaint; the thyme is in witness protection. I've given you your own pot, your own shelf, and a formal boundary. You are not a weed. You are a strong personality I housed badly. —Your wizard"

assert 1 <= len(ENTRY) <= 500, len(ENTRY)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
