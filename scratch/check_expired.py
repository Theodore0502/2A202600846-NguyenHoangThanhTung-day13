import json
import sys

sys.stdout.reconfigure(encoding='utf-8')

def check_expired_coupons():
    with open("run_output.json", "r", encoding="utf-8") as f:
        data = json.load(f)
    
    results = data.get("results", [])
    
    expired_runs = []
    for r in results:
        if "EXPIRED" in r["question"].upper():
            expired_runs.append(r)
            
    print(f"Total questions with EXPIRED coupon: {len(expired_runs)}")
    for r in expired_runs:
        print(f"QID: {r['qid']}")
        print(f"  Q: {r['question']}")
        print(f"  A: {r['answer']}")
        print("-" * 50)

if __name__ == "__main__":
    check_expired_coupons()
