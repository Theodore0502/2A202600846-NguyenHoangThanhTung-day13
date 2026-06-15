import json
target_qids = {"pub-003", "pub-022", "pub-093", "pub-103"}
with open("solution/logs/2026-06-15.log", "r", encoding="utf-8") as f:
    for line in f:
        try:
            data = json.loads(line)
            # Check if qid matches and if the timestamp is from the most recent run (we can filter by turn_index or timestamp)
            event_data = data.get("data", {})
            if event_data.get("qid") in target_qids:
                print(f"Timestamp: {data.get('timestamp')}")
                print(f"Event: {data.get('event')}")
                print(f"QID: {event_data.get('qid')}")
                print(f"Status: {event_data.get('status')}")
                print(f"Usage: {event_data.get('usage')}")
                print(f"Steps: {event_data.get('steps')}")
                print(f"Tools: {event_data.get('tools_used')}")
                print("-" * 40)
        except Exception as e:
            pass
