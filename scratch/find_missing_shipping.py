import json
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

def find_missing_shipping():
    with open("run_output.json", "r", encoding="utf-8") as f:
        run_data = json.load(f)
    results = {r["qid"]: r for r in run_data.get("results", [])}
    
    log_file = "solution/logs/2026-06-15.log"
    traces = {}
    with open(log_file, "r", encoding="utf-8") as f:
        for line in f:
            try:
                ev = json.loads(line)
                if ev.get("event") == "REQUEST_SUMMARY":
                    data = ev["data"]
                    qid = data.get("qid")
                    if qid and qid.startswith("pub-"):
                        traces[qid] = data
            except Exception:
                pass
                
    city_pat = r'(?i)\b(?:ha\s*noi|hà\s*nội|tp\s*hcm|hồ\s*chí\s*minh|ho\s*chi\s*minh|đà\s*nẵng|da\s*nẵng|da\s*nang|hải\s*phòng|hai\s*phong|đà\s*lạt|da\s*lat|vũng\s*tàu|vung\s*tau)\b'
    
    missing_count = 0
    for qid, res in results.items():
        q = res["question"]
        ans = res["answer"]
        
        log_data = traces.get(qid)
        if not log_data:
            continue
            
        trace = log_data.get("trace", [])
        
        # Check if calc_shipping was in trace
        has_calc_shipping = any(step.get("tool") == "calc_shipping" for step in trace)
        
        # Check if question mentions a city
        mentions_city = bool(re.search(city_pat, q))
        
        if mentions_city and not has_calc_shipping:
            # Check if we refused or not
            is_refusal = "Đơn hàng không thể thực hiện" in ans
            print(f"QID: {qid}")
            print(f"  Q: {q}")
            print(f"  A: {ans}")
            print(f"  Has calc_shipping: {has_calc_shipping}")
            print(f"  Is refusal: {is_refusal}")
            print("-" * 50)
            missing_count += 1
            
    print(f"Total questions mentioning city but no calc_shipping called: {missing_count}")

if __name__ == "__main__":
    find_missing_shipping()
