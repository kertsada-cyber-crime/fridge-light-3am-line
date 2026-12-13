"""Fridge light, 3 a.m. — one line, spoken by the light itself.

Writes a single line (<=160 chars, no trailing newline) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""

import os

LINE = (
    # leftover: cold lasagna | excuse: "just one bite" | blamed: the dog
    # turn: the light never blinks — it watched all night.
    "I watched him eat cold lasagna at 3 a.m. — 'just one bite,' he lied. "
    "At breakfast the dog gets blamed. I never blink."
)

assert 1 <= len(LINE) <= 160, f"line must be 1-160 chars, got {len(LINE)}"
assert "\n" not in LINE, "line must not contain a newline"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
