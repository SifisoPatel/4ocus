import time
import datetime
import json
import os
from pathlib import Path

SAVE_FILE = Path.home()
TASK_TIME = 25 * 60
BREAK_TIME = 5 * 60

def load_sessions():
        if not SAVE_FILE.exists():
                return []
        try:
                text = SAVE_FILE.read_text()
                return json.loads(text) if text.strip() else []
        except json.JSONDecodeError:
                print("Warning: session file corrupted, starting fresh")
                return []

def log_session(task, duration ):
        sessions = load_sessions()
        sessions.append({
                "task": task,
                "duration_min": duration,
                "date": datetime.date.today().isoformat(),
                "time": datetime.datetime.now().strftime("%H:%M")
        })
        try:
            SAVE_FILE.write_text(json.dumps(sessions, indent=2))
        except PermissionError:
                print("Warning: cant save session. Run from a folder you own")

def countdown(seconds, label):
        try: 
                while seconds:
                        mins, secs = divmod(seconds, 60)
                        print(f"\r{label}: {mins:02d}:{secs:02d}", end="", flush=True)
                        time.sleep(1)
                        seconds -= 1
                print(f"\r{label}: Done!           ")
                if os.name == 'posix':
                        os.system('say "Time up"')
                elif os.name == 'nt':
                        os.system('echo \x07')
        except KeyboardInterrupt:
                print("\nStopped early.")
                return False
        return True

def show_stats():
        sessions = load_sessions()
        if not SAVE_FILE.exists():
                print("No Sessions Yet")
                return
        
        today = datetime.date.today().isoformat()
        today_sessions = [s for s in sessions if s["date"] == today]
        today_min = sum(s["duration_min"] for s in today_sessions)
        print(f"\nToday:  {len(today_sessions)} sessions. {today_min} min focused")
        for s in today_sessions[-5:]:
                print(f" {s['time']} - {s['task']} ({s['duration_min']}m)")

def main(): 
            print("=== MIDAS FOCUS v1 ===")
            while True:
                    print("\n1. Start focus session\n2. Stats\n3. Exit")
                    choice = input("> ").strip()

                    if choice == "1":
                            task = input("Task name: ").strip() or "Deep Work"
                            print(f"\nStarting: {task}")
                            if countdown(TASK_TIME, "FOCUS"):
                                    log_session(task, TASK_TIME)
                                    print("Take a break")
                                    countdown(BREAK_TIME, "BREAK")
                    elif choice == "2":
                            show_stats()
                    elif choice == "3":
                            break
                    
if __name__ == "__main__":
        main()