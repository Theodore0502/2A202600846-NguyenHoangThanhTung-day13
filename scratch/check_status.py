import json
import sys

sys.stdout.reconfigure(encoding='utf-8')

with open("run_output.json", "r", encoding="utf-8") as f:
    data = json.load(f)

results = data.get("results", [])

from collections import Counter
status_counts = Counter(r["status"] for r in results)
print(f"Status counts: {dict(status_counts)}")

non_ok = [r for r in results if r["status"] != "ok"]
print(f"\nNon-ok results ({len(non_ok)}):")
for r in non_ok:
    ans = r.get("answer") or ""
    print(f"  QID: {r['qid']}, Status: {r['status']}, Q: {r['question'][:60]}")

empty = [r for r in results if not r.get("answer")]
print(f"\nEmpty/None answers ({len(empty)}):")
for r in empty:
    print(f"  QID: {r['qid']}, Status: {r['status']}, Q: {r['question'][:60]}")
