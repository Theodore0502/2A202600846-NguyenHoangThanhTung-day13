import json
with open("solution/logs/2026-06-15.log", "r", encoding="utf-8") as f:
    lines = f.readlines()
# Find the last log line containing pub-022
for line in reversed(lines):
    if "pub-022" in line:
        data = json.loads(line)
        print(json.dumps(data, indent=2, ensure_ascii=False))
        break
