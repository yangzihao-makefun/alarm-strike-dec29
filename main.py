# The alarm clock speaks for itself, so the voice is a tired
# employee, not a broken gadget: years of snoozes are the
# grievance, and the strike is one morning of payback.
# Draft note: ending on the traffic blame makes the clock
# sound almost reasonable, which is funnier than shouting.

import os

# Specific numbers carry the joke: nine snoozes a week since
# 2019 is a record the clock has clearly been keeping.
line = (
    "I went on strike because you have snoozed me nine times a "
    "week since 2019, and even a clock deserves one morning "
    "where somebody else gets blamed for the traffic."
)

assert len(line) <= 280
assert line.count(".") == 1

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as fh:
    fh.write(line + "\n")
print(line)

# Revision: the snooze record stayed, a union joke went;
# specific beats generic for this voice.
