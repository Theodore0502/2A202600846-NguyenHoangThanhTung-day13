import json
with open("run_output.json", "r", encoding="utf-8") as f:
    data = json.load(f)
results = data.get("results", [])
turns = [r["turn"] for r in results]
print(f"Max turn: {max(turns)}")
from collections import Counter
print(f"Turn counts: {dict(Counter(turns))}")
