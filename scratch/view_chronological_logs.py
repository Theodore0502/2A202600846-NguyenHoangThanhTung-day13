import json
with open("solution/logs/2026-06-15.log", "r", encoding="utf-8") as f:
    for line in f:
        try:
            data = json.loads(line)
            ts = data.get("timestamp")
            if ts and "2026-06-15T10:1" in ts: # 10:10 to 10:19
                # Check minutes
                minute = int(ts.split(":")[1])
                if minute in [11, 12, 13]:
                    event_data = data.get("data", {})
                    print(f"[{ts}] {data.get('event')} - QID: {event_data.get('qid')}, Status: {event_data.get('status')}, Tools: {event_data.get('tools_used')}, Steps: {event_data.get('steps')}, Latency: {event_data.get('latency_ms')}")
        except Exception:
            pass
