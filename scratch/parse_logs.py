import json
import sys

sys.stdout.reconfigure(encoding='utf-8')

def parse_logs():
    log_file = "solution/logs/2026-06-15.log"
    
    with open(log_file, "r", encoding="utf-8") as f:
        lines = f.readlines()
        
    request_summaries = []
    for line in lines:
        try:
            ev = json.loads(line)
            if ev.get("event") == "REQUEST_SUMMARY":
                data = ev["data"]
                if data.get("qid", "").startswith("pub-"):
                    request_summaries.append(data)
        except Exception:
            pass
            
    print(f"Total pub- REQUEST_SUMMARY events: {len(request_summaries)}")
    
    # Check trace lengths
    trace_lengths = [len(r.get("trace", [])) for r in request_summaries]
    print(f"Trace length distribution: 0: {trace_lengths.count(0)}, 1: {trace_lengths.count(1)}, 2: {trace_lengths.count(2)}, 3+: {sum(1 for l in trace_lengths if l >= 3)}")
    
    # Print requests with non-empty trace
    printed = 0
    for r in request_summaries:
        trace = r.get("trace", [])
        if len(trace) > 0 and printed < 5:
            print(f"QID: {r.get('qid')}")
            print(f"  Q: {r.get('question')}")
            print(f"  A: {r.get('answer')}")
            for step in trace:
                print(f"    Action: {step.get('action')}")
                print(f"    Tool: {step.get('tool')} -> Obs: {step.get('observation')}")
            print("-" * 50)
            printed += 1

if __name__ == "__main__":
    parse_logs()
