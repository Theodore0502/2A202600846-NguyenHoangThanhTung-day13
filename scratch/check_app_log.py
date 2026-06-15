import os
import sys
import time

sys.stdout.reconfigure(encoding='utf-8')

def check_app_log():
    log_file = "solution/logs/2026-06-15.log"
    if os.path.exists(log_file):
        size = os.path.getsize(log_file)
        print(f"File: {log_file}")
        print(f"Size: {size} bytes")
        # Read last 5 lines
        with open(log_file, "r", encoding="utf-8", errors="ignore") as f:
            lines = f.readlines()
            print(f"Total lines: {len(lines)}")
            print("\nLast 5 lines:")
            for l in lines[-5:]:
                print(l.strip())
    else:
        print(f"File {log_file} does not exist.")

if __name__ == "__main__":
    check_app_log()
