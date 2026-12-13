"""Write the funniest one-line excuse for being late to /output/entry.txt."""

import os

LINE = (
    "Sorry I'm late: I set five alarms, and they formed a union "
    "and negotiated a later start."
)

assert 1 <= len(LINE) <= 200, len(LINE)
assert "\n" not in LINE and LINE == LINE.strip() and LINE.isprintable()
assert "Sorry I'm late" in LINE  # the excuse, up front
assert "five alarms" in LINE  # the specific setup
assert "formed a union" in LINE  # the absurd turn
assert LINE.endswith("negotiated a later start.")  # deadpan punchline
assert LINE.count("alarms") == 1 and LINE.count("union") == 1
assert LINE.index("five alarms") < LINE.index("formed a union")  # setup before turn

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
