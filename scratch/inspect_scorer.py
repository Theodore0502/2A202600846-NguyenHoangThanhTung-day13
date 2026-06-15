import sys
import os
import zipfile

sys.stdout.reconfigure(encoding='utf-8')

zip_path = r"d:\AI20K\Day 13\Day-13-Lab-Observathon\public-score\observathon-public-score-windows-x64\observathon-score\_internal\base_library.zip"

if os.path.exists(zip_path):
    print("Listing files in base_library.zip matching 'score' or 'observathon':")
    with zipfile.ZipFile(zip_path, 'r') as z:
        for name in z.namelist():
            if "score" in name.lower() or "observathon" in name.lower():
                print(f"  {name}")
else:
    print("base_library.zip not found.")
