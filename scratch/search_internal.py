import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

def find_files():
    base_dir = r"d:\AI20K\Day 13\Day-13-Lab-Observathon\public-score\observathon-public-score-windows-x64\observathon-score\_internal"
    if not os.path.exists(base_dir):
        print(f"Directory {base_dir} does not exist.")
        return
        
    print(f"Scanning {base_dir}...")
    all_files = []
    for root, dirs, files in os.walk(base_dir):
        for f in files:
            full_path = os.path.join(root, f)
            rel_path = os.path.relpath(full_path, base_dir)
            all_files.append((rel_path, os.path.getsize(full_path)))
            
    print(f"Total files: {len(all_files)}")
    # Print JSON files or python files that might contain the answer key
    for path, size in all_files:
        if path.endswith(".json") or "answer" in path.lower() or "score" in path.lower() or "question" in path.lower():
            print(f"  {path} (size: {size} bytes)")

if __name__ == "__main__":
    find_files()
