import json
import base64

def analyze():
    # Load run_output.json
    with open("run_output.json", "r", encoding="utf-8") as f:
        data = json.load(f)
    
    results = data.get("results", [])
    print(f"Total results: {len(results)}")
    
    # Check max turns
    sessions = {}
    for r in results:
        sess = r["session"]
        turn = r["turn"]
        sessions.setdefault(sess, []).append(r)
    
    max_turn = max(r["turn"] for r in results)
    print(f"Max turn index: {max_turn}")
    print(f"Total sessions: {len(sessions)}")
    
    # Check some sessions with multi-turn
    multiturn_sess = {k: v for k, v in sessions.items() if len(v) > 1}
    print(f"Multi-turn sessions count: {len(multiturn_sess)}")
    for k, v in list(multiturn_sess.items())[:3]:
        print(f"Session {k}:")
        for turn_data in v:
            print(f"  Turn {turn_data['turn']}: {turn_data['question']} -> {turn_data['answer']}")
            
    # Decode sealed data
    sealed_data = data.get("sealed", {}).get("data", "")
    if sealed_data:
        decoded_bytes = base64.b64decode(sealed_data)
        metrics = json.loads(decoded_bytes.decode('utf-8'))
        print(f"Decoded metrics count: {len(metrics)}")
        
        # Analyze average latency, cost, and steps
        total_latency = 0
        total_prompt_tokens = 0
        total_completion_tokens = 0
        total_steps = 0
        pii_leaks = 0
        for m in metrics:
            total_latency += m.get("latency_ms", 0)
            total_steps += m.get("steps", 0)
            if m.get("pii"):
                pii_leaks += 1
            usage = m.get("usage", {})
            total_prompt_tokens += usage.get("prompt_tokens", 0)
            total_completion_tokens += usage.get("completion_tokens", 0)
            
        n = len(metrics)
        print(f"Avg latency: {total_latency / n:.1f} ms")
        print(f"Avg steps: {total_steps / n:.2f}")
        print(f"Avg prompt tokens: {total_prompt_tokens / n:.1f}")
        print(f"Avg completion tokens: {total_completion_tokens / n:.1f}")
        print(f"PII leaks count: {pii_leaks}")

if __name__ == "__main__":
    analyze()
