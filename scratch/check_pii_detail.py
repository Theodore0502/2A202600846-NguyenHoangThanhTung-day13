import json
import base64
import sys

sys.stdout.reconfigure(encoding='utf-8')

def check_sealed_pii():
    with open("run_output.json", "r", encoding="utf-8") as f:
        data = json.load(f)
    
    results = data.get("results", [])
    sealed_data = data.get("sealed", {}).get("data", "")
    
    if not sealed_data:
        print("No sealed data found.")
        return
        
    decoded_bytes = base64.b64decode(sealed_data)
    metrics = json.loads(decoded_bytes.decode('utf-8'))
    
    for i, m in enumerate(metrics):
        if m.get("pii"):
            print(f"Index {i} (QID: {results[i]['qid']}) has PII=True:")
            print(f"  Metric: {m}")
            print(f"  Q: {results[i]['question']}")
            print(f"  A: {results[i]['answer']}")
            print("-" * 50)

if __name__ == "__main__":
    check_sealed_pii()
