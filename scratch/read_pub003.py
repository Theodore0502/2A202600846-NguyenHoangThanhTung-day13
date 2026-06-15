import json
with open("solution/logs/2026-06-15.log", "r", encoding="utf-8") as f:
    lines = f.readlines()
# Let's search for the line with pub-003-0 timestamp around 10:11
for line in lines:
    if "pub-003" in line and "2026-06-15T10:11:" in line:
        data = json.loads(line)
        print(json.dumps(data, indent=2, ensure_ascii=False))
