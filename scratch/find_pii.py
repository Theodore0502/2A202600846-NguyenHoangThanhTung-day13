import json
import base64
import sys

# Ensure UTF-8 printing
sys.stdout.reconfigure(encoding='utf-8')

def find_pii_leaks():
    with open("run_output.json", "r", encoding="utf-8") as f:
        data = json.load(f)
    
    results = data.get("results", [])
    sealed_data = data.get("sealed", {}).get("data", "")
    
    if not sealed_data:
        print("No sealed data found.")
        return
        
    decoded_bytes = base64.b64decode(sealed_data)
    metrics = json.loads(decoded_bytes.decode('utf-8'))
    
    leaks = []
    for i, m in enumerate(metrics):
        if m.get("pii"):
            leaks.append((results[i], m))
            
    print(f"Found {len(leaks)} leaks:")
    for res, m in leaks:
        print(f"QID: {res['qid']}")
        print(f"  Q: {res['question']}")
        print(f"  A: {res['answer']}")
        print(f"  Tools: {m.get('tools_used')}")
        print("-" * 40)

if __name__ == "__main__":
    find_pii_leaks()
