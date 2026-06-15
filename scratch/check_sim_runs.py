import json
from collections import defaultdict
import sys

sys.stdout.reconfigure(encoding='utf-8')

runs = []
current_run = []
last_ts = 0

with open("solution/logs/2026-06-15.log", "r", encoding="utf-8") as f:
    for line in f:
        try:
            data = json.loads(line)
            if data.get("event") == "REQUEST_SUMMARY":
                ts_str = data.get("timestamp")
                # Parse timestamp to epoch seconds
                import dateutil.parser
                ts = dateutil.parser.isoparse(ts_str).timestamp()
                if not current_run or ts - last_ts < 300: # 5 minutes threshold
                    current_run.append(data)
                else:
                    runs.append(current_run)
                    current_run = [data]
                last_ts = ts
        except Exception as e:
            pass
if current_run:
    runs.append(current_run)

print(f"Total runs found: {len(runs)}")
for idx, run in enumerate(runs):
    start_time = run[0]["timestamp"]
    end_time = run[-1]["timestamp"]
    statuses = defaultdict(int)
    total_latency = 0
    max_latency = 0
    total_tokens = 0
    steps_list = []
    
    for req in run:
        d = req["data"]
        statuses[d.get("status")] += 1
        lat = d.get("latency_ms", 0)
        total_latency += lat
        if lat > max_latency:
            max_latency = lat
        
        usage = d.get("usage") or {}
        comp_tok = usage.get("completion_tokens", 0)
        total_tokens += comp_tok
        steps_list.append(d.get("steps", 0))
        
    avg_lat = total_latency / len(run) if run else 0
    avg_tokens = total_tokens / len(run) if run else 0
    max_steps = max(steps_list) if steps_list else 0
    print(f"Run {idx + 1}: Start: {start_time} | End: {end_time} | Count: {len(run)}")
    print(f"  Statuses: {dict(statuses)}")
    print(f"  Avg Latency: {avg_lat:.1f}ms | Max Latency: {max_latency}ms")
    print(f"  Avg Comp Tokens: {avg_tokens:.1f}")
    print(f"  Max Steps: {max_steps}")
    print("-" * 50)
