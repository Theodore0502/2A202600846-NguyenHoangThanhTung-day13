import sys
import os

sys.stdout.reconfigure(encoding='utf-8')

internal_path = r"d:\AI20K\Day 13\Day-13-Lab-Observathon\public-score\observathon-public-score-windows-x64\observathon-score\_internal"
if internal_path not in sys.path:
    sys.path.insert(0, internal_path)

import observathon_score

print(f"observathon_score.__file__: {observathon_score.__file__}")
print(f"observathon_score.__path__: {observathon_score.__path__}")

print("\nAll sys.modules containing 'score' or 'observathon':")
for name, mod in list(sys.modules.items()):
    if "score" in name.lower() or "observathon" in name.lower():
        print(f"  {name}: {getattr(mod, '__file__', 'No file')}")
