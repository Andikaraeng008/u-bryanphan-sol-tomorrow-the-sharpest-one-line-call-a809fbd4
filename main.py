import os

ENTRY = "SOL closes tomorrow at $64.20 as short sellers covering above $62.67 force market makers to chase spot into the close."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
