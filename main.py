import os

# Entry line limit: 120 characters max.
OPENING = "The dust and I have a deal: "
TERMS = "I give it a head start, it gives me job security. "
PUNCH = "Professional courtesy."
LINE = OPENING + TERMS + PUNCH

MAX_LEN = 120

if len(LINE) > MAX_LEN:
    raise ValueError("line exceeds 120 characters")

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
