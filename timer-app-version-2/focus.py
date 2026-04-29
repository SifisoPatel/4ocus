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

