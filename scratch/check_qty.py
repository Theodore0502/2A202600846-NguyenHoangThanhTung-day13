import json
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

def check_quantities():
    with open("run_output.json", "r", encoding="utf-8") as f:
        data = json.load(f)
    
    results = data.get("results", [])
    
    no_qty_questions = []
    for r in results:
        q = r["question"]
        # Try to see if there is a number representing quantity
        # Parse logic from wrapper.py
        qty = None
        match = re.search(r'(?i)\b(?:mua|buy|lấy|lay|đặt|dat|order|cần|can|muốn\s+mua|muon\s+mua)\s*(\d+)\b', q)
        if match:
            qty = int(match.group(1))
        else:
            match2 = re.search(r'(?i)\b(\d+)\s*(?:iphone|ipad|macbook|airpods|samsung|oppo|nokia|sony|item|chiếc|chiec|cái|cai|sản\s+phẩm|san\s+pham)\b', q)
            if match2:
                qty = int(match2.group(1))
                
        if qty is None:
            no_qty_questions.append(r)
            
    print(f"Total questions without parsed quantity: {len(no_qty_questions)}")
    for r in no_qty_questions[:20]:
        print(f"QID: {r['qid']}")
        print(f"  Q: {r['question']}")
        print(f"  A: {r['answer']}")
        print("-" * 50)

if __name__ == "__main__":
    check_quantities()
