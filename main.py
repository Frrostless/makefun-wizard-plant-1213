import os

# Wizard apology note entry: writes the entry text to entry.txt.
# Final version v5.

ENTRY = "Dear Ivy, I am sorry I pruned you during the argument with the mirror. You were not the one who called me \"a hedge with a hat.\" That was the mirror, and it has been covered. Your cuttings are in water on the sill, each labelled with the date, like an apology with paperwork. Grow back crooked if you like. I won't straighten what I broke. —W."

assert 1 <= len(ENTRY) <= 500, len(ENTRY)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
