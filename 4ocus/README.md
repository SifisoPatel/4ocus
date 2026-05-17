# 4'oCus

A dead-simple CLI Pomodoro tracker for focused work.  
No bloat, no cloud, no dependencies. It just runs, tracks, and saves your sessions locally.



## Features

- **Auto-save sessions** to `~/.focus.json` in JSON format
- **Weekly + daily stats** to see your focus time at a glance  
- **Custom work/break times** - run 25/5, 50/10, or whatever works for you
- **Crash-safe** - handles Ctrl+C and partial sessions without losing data
- **Zero dependencies** - works with Python 3.6+ out of the box

## Install & Run

```bash
git clone https://github.com/yourname/4ocus
cd 4ocus
python 4ocus.py
```

That's it. No pip install needed.

## Usage

````
=== 4'oCus ===

1. Start focus session
2. Stats
3. Settings
4. Exit
````


1.Start focus session: Enter your task, set work/break times, and start focusing. Press Ctrl+C to stop early.

2.Stats: View today's sessions and last 7 days total focus time.

3.Settings: Shows where your data is saved.

## Data Storage

All sessions are saved to ~/.focus.json as plain JSON. You own your data.
Example:
```
{
  "task": "Write report",
  "duration_sec": 1500,
  "duration_min": 25,
  "date": "2025-09-04",
  "time": "14:30"
}
```

## Roadmap

-Desktop notifications
-CSV export
-Hotkeys for start/pause
-Desktop widget mode
-Open an issue if you want a feature added.

## License

MIT License - see LICENSE for details.
