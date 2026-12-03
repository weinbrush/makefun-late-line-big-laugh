"""Entry for make.fun u-adzinsyariif-late-line-big-laugh-5cda898d.

Writes exactly one line to the output directory: the funniest excuse
for being late to work. Standard library only, no network,
deterministic: both runs write the same bytes.
"""
import hashlib
import os

LINE = "My train arrived on time. I was on a different train. We are no longer speaking."

OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")

os.makedirs(OUT, exist_ok=True)
path = os.path.join(OUT, "entry.txt")
with open(path, "w", encoding="utf-8") as f:
    f.write(LINE + "\n")

# Verify the write: read it back and fail hard if the bytes are wrong,
# so a broken copy can never pass as a valid entry.
with open(path, "rb") as f:
    data = f.read()
assert data == (LINE + "\n").encode("utf-8"), "entry.txt mismatch"
assert 1 <= len(LINE) <= 140, "line must be 1-140 characters"
print("entry.txt sha256:", hashlib.sha256(data).hexdigest())
print("line length:", len(LINE))
