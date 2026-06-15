import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

def find_strings(filepath):
    print(f"Searching {filepath}...")
    try:
        with open(filepath, "rb") as f:
            content = f.read()
    except Exception as e:
        print(f"Error reading file: {e}")
        return
        
    print(f"File size: {len(content)} bytes")
    
    # Search for "pub-01" or similar
    matches = [m.start() for m in re.finditer(b"pub-01", content)]
    print(f"Found {len(matches)} occurrences of 'pub-01' in binary.")
    
    for idx in matches[:5]:
        start = max(0, idx - 50)
        end = min(len(content), idx + 200)
        chunk = content[start:end]
        printable = []
        for b in chunk:
            if 32 <= b <= 126 or b == 10 or b == 13:
                printable.append(chr(b))
            else:
                printable.append(".")
        print(f"--- Occur at {idx}: {''.join(printable)}")

if __name__ == "__main__":
    find_strings(r"d:\AI20K\Day 13\Day-13-Lab-Observathon\bin\public\observathon-score")
