import os

OUTPUT_DIR = os.environ.get("OUTPUT_DIR", "/output")
os.makedirs(OUTPUT_DIR, exist_ok=True)

ENTRY = "Mercury retrograde says your pull request gets approved in six minutes by a reviewer who read none of it."

assert 1 <= len(ENTRY) <= 159, "entry must be 1-159 characters"
assert ENTRY.strip(), "entry must not be only whitespace"

with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
