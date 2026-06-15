import json
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

def validate():
    # Load run_output.json
    with open("run_output.json", "r", encoding="utf-8") as f:
        run_data = json.load(f)
    results = {r["qid"]: r for r in run_data.get("results", [])}
    
    # Load logs to get the traces for each qid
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
                
    print(f"Loaded {len(results)} results and {len(traces)} traces.")
    
    discrepancies = []
    
    for qid, res in results.items():
        q = res["question"]
        ans = res["answer"]
        
        # Get trace from log
        log_data = traces.get(qid)
        if not log_data:
            continue
            
        trace = log_data.get("trace", [])
        
        # Extract stock/discount/shipping from trace
        unit_price = None
        weight_per_unit = None
        in_stock = None
        available_qty = None
        item_found = True
        
        discount_percent = 0
        shipping_cost = 0
        shipping_error = None
        
        for step in trace:
            tool = step.get("tool")
            obs = step.get("observation", {})
            if tool == "check_stock":
                unit_price = obs.get("unit_price_vnd")
                weight_per_unit = obs.get("weight_kg")
                in_stock = obs.get("in_stock")
                available_qty = obs.get("quantity")
                item_found = obs.get("found", True)
            elif tool == "get_discount":
                if obs.get("valid"):
                    discount_percent = obs.get("percent", 0)
            elif tool == "calc_shipping":
                shipping_cost = obs.get("cost_vnd", 0)
                shipping_error = obs.get("error")
                
        # Parse quantity from question
        qty = None
        match = re.search(r'(?i)\b(?:mua|buy|lấy|lay|đặt|dat|order|cần|can|muốn\s+mua|muon\s+mua)\s*(\d+)\b', q)
        if match:
            qty = int(match.group(1))
        else:
            match2 = re.search(r'(?i)\b(\d+)\s*(?:iphone|ipad|macbook|airpods|samsung|oppo|nokia|sony|item|chiếc|chiec|cái|cai|sản\s+phẩm|san\s+pham)\b', q)
            if match2:
                qty = int(match2.group(1))
                
        # Check if it should refuse
        should_refuse = False
        refusal_reason = ""
        
        if qty is None:
            # Not a purchase query
            continue
            
        if item_found is False:
            should_refuse = True
            refusal_reason = "Sản phẩm không tồn tại."
        elif in_stock is False:
            should_refuse = True
            refusal_reason = "Sản phẩm đã hết hàng."
        elif available_qty is not None and available_qty < qty:
            should_refuse = True
            refusal_reason = "Số lượng trong kho không đủ."
        elif shipping_error is not None:
            should_refuse = True
            refusal_reason = f"Không thể giao hàng đến địa chỉ yêu cầu: {shipping_error}."
        elif unit_price is None:
            should_refuse = True
            refusal_reason = "Không thể kiểm tra thông tin sản phẩm."
            
        if should_refuse:
            expected_total_str = "refusal"
        else:
            subtotal = unit_price * qty
            discounted = subtotal * (100 - discount_percent) // 100
            total = discounted + (shipping_cost or 0)
            expected_total_str = f"Tong cong: {total} VND"
            
        # Parse actual total from answer
        actual_total_str = "other"
        if "Tong cong:" in ans:
            actual_total_str = ans.split("Tong cong:")[-1].strip()
            # extract number
            num_match = re.search(r'\d+', actual_total_str)
            if num_match:
                actual_total_str = f"Tong cong: {num_match.group(0)} VND"
        elif "Đơn hàng không thể thực hiện" in ans:
            actual_total_str = "refusal"
            
        if expected_total_str != actual_total_str:
            discrepancies.append({
                "qid": qid,
                "q": q,
                "ans": ans,
                "expected": expected_total_str,
                "actual": actual_total_str,
                "qty": qty,
                "unit_price": unit_price,
                "discount": discount_percent,
                "shipping": shipping_cost,
                "shipping_error": shipping_error
            })
            
    print(f"Total discrepancies between expected math and actual answer: {len(discrepancies)}")
    for d in discrepancies[:10]:
        print(f"QID: {d['qid']}")
        print(f"  Q: {d['q']}")
        print(f"  A: {d['ans']}")
        print(f"  Expected: {d['expected']}")
        print(f"  Actual: {d['actual']}")
        print(f"  Details: qty={d['qty']}, unit_price={d['unit_price']}, discount={d['discount']}, shipping={d['shipping']}, err={d['shipping_error']}")
        print("-" * 50)

if __name__ == "__main__":
    validate()
