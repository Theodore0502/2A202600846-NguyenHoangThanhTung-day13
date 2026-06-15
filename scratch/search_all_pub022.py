import json
with open("solution/logs/2026-06-15.log", "r", encoding="utf-8") as f:
    for line in f:
        if "pub-022" in line:
            data = json.loads(line)
            print(f"Timestamp: {data.get('timestamp')}, Event: {data.get('event')}, Status: {data.get('data', {}).get('status')}, Steps: {data.get('data', {}).get('steps')}, Tools: {data.get('data', {}).get('tools_used')}, Latency: {data.get('data', {}).get('latency_ms')}")
