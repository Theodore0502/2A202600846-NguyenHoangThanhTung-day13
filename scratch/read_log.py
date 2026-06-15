import os
import glob
import sys

sys.stdout.reconfigure(encoding='utf-8')

def find_logs():
    tasks_dir = r"C:\Users\TUNG\.gemini\antigravity-ide\brain\11a5fd6b-b11d-45c8-89e1-ca3a0cb9e546\.system_generated\tasks"
    if not os.path.exists(tasks_dir):
        print(f"Directory {tasks_dir} does not exist.")
        return
        
    print(f"Files in tasks_dir:")
    for f in os.listdir(tasks_dir):
        full = os.path.join(tasks_dir, f)
        print(f"  {f} ({os.path.getsize(full)} bytes)")
        
    # Find task-874.log or similar
    log_file = os.path.join(tasks_dir, "task-874.log")
    if os.path.exists(log_file):
        print(f"\nLast 20 lines of {log_file}:")
        with open(log_file, "r", encoding="utf-8", errors="ignore") as f:
            lines = f.readlines()
            for line in lines[-20:]:
                print(line.strip())
    else:
        print(f"\nLog file {log_file} does not exist.")

if __name__ == "__main__":
    find_logs()
