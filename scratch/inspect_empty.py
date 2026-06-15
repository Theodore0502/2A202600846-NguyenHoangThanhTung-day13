import json
import sys

sys.stdout.reconfigure(encoding='utf-8')

with open("run_output.json", "r", encoding="utf-8") as f:
    data = json.load(f)

results = data.get("results", [])

target_qids = ["pub-003", "pub-022", "pub-093", "pub-102", "pub-103", "pub-108", "pub-109", "pub-110", "pub-111", "pub-112", "pub-113", "pub-114", "pub-115", "pub-116", "pub-117", "pub-118", "pub-119", "pub-120"]

for r in results:
    if r["qid"] in target_qids:
        print(f"QID: {r['qid']}")
        print(f"  Question: {r['question']}")
        print(f"  Answer:   {repr(r.get('answer'))}")
        print(f"  Status:   {r.get('status')}")
        print("-" * 50)
