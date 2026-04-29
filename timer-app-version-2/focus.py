import time
import datetime
import json
import os
from pathlib import Path

SAVE_FILE = Path.home()
TASK_TIME = 25 * 60
BREAK_TIME = 5 * 60

def log_session(task, duration ):
        sessions: []
        if SAVE_FILE.exists():
                sessions = json.loads(SAVE_FILE.read_text())
        sessions.append({
                "task": task,
                "duration_min": duration,
                "date": datetime.date.today().isoformat(),
                "time": datetime.datetime.now().strftime("%H:%M")
        })
        SAVE_FILE.write_text(json.dumps(sessions, indent=2))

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
        if not SAVE_FILE.exists():
                print("No Sessions Yet")
                return
        sessions = json.loads(SAVE_FILE.read_text())
        today = datetime.date.today().isoformat()
        today_sessions = [s for s in sessions if s["date"] == today]
        today_min = sum(s["duration_min"] for s in today_sessions)
        print(f"\nToday:  {len(today_sessions)} sessions. {total_min} min focused")
        for s in today_sessions[-5:]:
                print(f" {s['time']} - {s['task']} ({s['duration_min']}m)")

