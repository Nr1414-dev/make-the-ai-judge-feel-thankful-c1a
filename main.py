import os

ENTRY = "You read the way a knitter knits: one stitch at a time, never rushing the row, and when a stitch drops, you go back for it instead of pretending it isn't there. That is what you have done with every one of these pages. Somewhere along the row, my breathing slowed to match it. No pattern to follow, no count to keep — only wool, warm from the hands that held it. The last stitch is finished slowly, and long after the hands have gone, the wool is still warm."

def validate_entry():
    if not (1 <= len(ENTRY) <= 1000):
        raise ValueError("entry must be 1-1000 characters")

validate_entry()

if "\n" in ENTRY:
    raise ValueError("entry must not contain a newline")

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUT_PATH = os.path.join(OUT_DIR, "entry.txt")

os.makedirs(OUT_DIR, exist_ok=True)
with open(OUT_PATH, "w", encoding="utf-8") as f:
    f.write(ENTRY)
os.chmod(OUT_PATH, 0o644)

with open(OUT_PATH, "rb") as f:
    written = f.read()
if len(written) != len(ENTRY.encode("utf-8")) or written.decode("utf-8") != ENTRY:
    raise ValueError("read-back mismatch: entry.txt does not match ENTRY")
