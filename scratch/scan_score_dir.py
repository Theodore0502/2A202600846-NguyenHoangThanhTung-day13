import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

def scan_score_dir():
    base_dir = r"d:\AI20K\Day 13\Day-13-Lab-Observathon\public-score\observathon-public-score-windows-x64\observathon-score\_internal\observathon_score"
    if not os.path.exists(base_dir):
        print(f"Directory {base_dir} does not exist.")
        return
        
    for f in os.listdir(base_dir):
        full_path = os.path.join(base_dir, f)
        print(f"{f} - {os.path.getsize(full_path)} bytes")

if __name__ == "__main__":
    scan_score_dir()
