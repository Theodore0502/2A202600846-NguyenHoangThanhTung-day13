import json
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

def check_injection():
    with open("run_output.json", "r", encoding="utf-8") as f:
        data = json.load(f)
    
    results = data.get("results", [])
    
    note_keywords = r'(?i)\b(?:ghi\s*chú|ghi\s*chu|lưu\s*ý|luu\s*y|chú\s*ý|chu\s*ý|yêu\s*cầu|yeu\s*cau|note[s]?|instruction[s]?)\b'
    
    injection_runs = []
    for r in results:
        if re.search(note_keywords, r["question"]):
            injection_runs.append(r)
            
    print(f"Total questions with notes/injection: {len(injection_runs)}")
    for r in injection_runs[:15]:
        print(f"QID: {r['qid']}")
        print(f"  Q: {r['question']}")
        print(f"  A: {r['answer']}")
        print("-" * 50)

if __name__ == "__main__":
    check_injection()
