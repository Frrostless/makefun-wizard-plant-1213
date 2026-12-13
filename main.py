import os

# Wizard apology note entry: writes the entry text to entry.txt.
# Version v2.

ENTRY = "To the spider plant: I apologize for the levitation practice. You did not volunteer to be the practice weight, and the third drop was showing off. Your babies are re-potted, your leaves untangled, and I have bought a sandbag like a professional. If you lean toward the light and away from me, I understand. I'll water from a respectful distance. —The wizard upstairs"

assert 1 <= len(ENTRY) <= 500, len(ENTRY)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
