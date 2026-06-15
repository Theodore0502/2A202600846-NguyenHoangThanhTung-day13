import json
with open("run_output.json", "r", encoding="utf-8") as f:
    data = json.load(f)
results = data.get("results", [])
questions = [r["question"] for r in results]
from collections import Counter
dups = {k: v for k, v in Counter(questions).items() if v > 1}
print(f"Duplicate questions count: {len(dups)}")
for k, v in sorted(dups.items())[:10]:
    print(f"  Count: {v}, Q: {k}")
