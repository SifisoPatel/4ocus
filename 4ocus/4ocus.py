#!/usr/bin/env python3
__version__ = "0.1.0"
__author__ = "Sifiso Patel"

import time
import datetime
import json
import os
from pathlib import Path

SAVE_FILE = Path.home() / ".focus.json"

def load_sessions():
    if not SAVE_FILE.exists():
        return []
    try:
        text = SAVE_FILE.read_text()
        return json.loads(text) if text.strip() else []
    except json.JSONDecodeError:
        print("Warning: session file corrupted, starting fresh")
        return []

def log_session(task, duration_sec):
    sessions = load_sessions()
    sessions.append({
        "task": task,
        "duration_sec": duration_sec,
        "duration_min": round(duration_sec / 60),
        "date": datetime.date.today().isoformat(),
        "time": datetime.datetime.now().strftime("%H:%M")
    })
    try:
        SAVE_FILE.write_text(json.dumps(sessions, indent=2))
    except PermissionError:
        print("Warning: cant save session. Run from a folder you own")

def countdown(seconds, label):
    start = time.time()
    end = start + seconds

    try:
        while True:
            remaining = int(end - time.time())
            if remaining <= 0:
                break

            mins, secs = divmod(remaining, 60)
            print(f"\r{label}: {mins:02d}:{secs:02d}", end="", flush=True)
            time.sleep(0.5)

        print(f"\r{label}: Done! ")
        notify("Time up")

    except KeyboardInterrupt:
        elapsed = int(time.time() - start)
        print(f"\nStopped early at {elapsed//60}m {elapsed%60}s")
        return False, elapsed

    return True, seconds

def notify(msg):
    if os.name == 'posix':
        os.system(f'say "{msg}"')
    elif os.name == 'nt':
        os.system('echo \x07')

def show_stats():
    sessions = load_sessions()
    if not sessions:
        print("No Sessions Yet")
        return

    today = datetime.date.today().isoformat()
    today_sessions = [s for s in sessions if s["date"] == today]
    today_min = sum(s["duration_min"] for s in today_sessions)

    week_ago = datetime.date.today() - datetime.timedelta(days=7)
    week_sessions = [s for s in sessions if s["date"] >= week_ago.isoformat()]
    week_min = sum(s["duration_min"] for s in week_sessions)

    print(f"\nToday: {len(today_sessions)} sessions, {today_min} min focused")
    print(f"Last 7 days: {len(week_sessions)} sessions, {week_min} min focused")
    print("\nRecent sessions:")
    for s in sessions[-5:]:
        print(f" {s['date']} {s['time']} - {s['task']} ({s['duration_min']}m)")

def run_pomodoro_loop(task, work_min=25, break_min=5):
    work_sec = work_min * 60
    break_sec = break_min * 60
    session_count = 0

    try:
        while True:
            session_count += 1
            print(f"\n=== Session {session_count} ===")
            print(f"Starting: {task} | {work_min}m work / {break_min}m break")

            completed, elapsed = countdown(work_sec, "FOCUS")
            if not completed:
                if elapsed > 60: # only log if >1min
                    log_session(task, elapsed)
                break

            log_session(task, work_sec)

            print(f"\nSession {session_count} complete! Take a break")
            completed, _ = countdown(break_sec, "BREAK")
            if not completed:
                break

            print("\nBreak over. Press Ctrl+C to stop, or wait 3s to continue...")
            try:
                time.sleep(3)
            except KeyboardInterrupt:
                print("\nStopping pomodoro loop.")
                break

    except KeyboardInterrupt:
        print(f"\nStopped. Completed {session_count - 1} full sessions.")

def main():
    print("=== 4'oCus ===")
    while True:
        print("\n1. Start focus session\n2. Stats\n3. Settings\n4. Exit")
        choice = input("> ").strip()

        if choice == "1":
            task = input("Task name: ").strip() or "Deep Work"
            work = input("Work minutes [25]: ").strip()
            brk = input("Break minutes [5]: ").strip()
            work_min = int(work) if work.isdigit() else 25
            break_min = int(brk) if brk.isdigit() else 5
            run_pomodoro_loop(task, work_min, break_min)

        elif choice == "2":
            show_stats()

        elif choice == "3":
            print(f"Data saved to: {SAVE_FILE}")

        elif choice == "4":
            break

if __name__ == "__main__":
    main()