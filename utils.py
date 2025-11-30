# utils.py
import sqlite3
from pathlib import Path
import json
from datetime import datetime, timedelta
import random

DB_SCHEMA = """
CREATE TABLE IF NOT EXISTS sessions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    subject TEXT,
    start_ts TEXT,
    end_ts TEXT,
    duration_min INTEGER,
    breaks_min INTEGER,
    mood INTEGER,         -- 0..4
    notes TEXT
);
CREATE TABLE IF NOT EXISTS settings (
    key TEXT PRIMARY KEY,
    value TEXT
);
"""

def init_db(db_path="data/mindsync.db"):
    db = Path(db_path)
    conn = sqlite3.connect(str(db))
    cur = conn.cursor()
    cur.executescript(DB_SCHEMA)
    conn.commit()
    conn.close()

def insert_session(db_path, subject, start_ts, end_ts, duration_min, breaks_min=0, mood=2, notes=""):
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    cur.execute("INSERT INTO sessions (subject,start_ts,end_ts,duration_min,breaks_min,mood,notes) VALUES (?,?,?,?,?,?,?)",
                (subject, start_ts, end_ts, duration_min, breaks_min, mood, notes))
    conn.commit()
    conn.close()

def fetch_sessions(db_path, since_days=14):
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    cutoff = (datetime.now() - timedelta(days=since_days)).isoformat()
    cur.execute("SELECT id,subject,start_ts,end_ts,duration_min,breaks_min,mood,notes FROM sessions WHERE start_ts >= ? ORDER BY start_ts DESC", (cutoff,))
    rows = cur.fetchall()
    conn.close()
    keys = ["id","subject","start_ts","end_ts","duration_min","breaks_min","mood","notes"]
    return [dict(zip(keys, r)) for r in rows]

def load_mock_data(path="data/mock_data.json"):
    p = Path(path)
    if p.exists():
        return
    mock = []
    now = datetime.now()
    for i in range(8):
        d = now - timedelta(days=i)
        mock.append({
            "subject": random.choice(["Math", "DSA", "Physics", "Project"]),
            "start_ts": (d - timedelta(hours=1)).isoformat(),
            "end_ts": d.isoformat(),
            "duration_min": random.choice([25,45,60,90]),
            "breaks_min": random.choice([5,10,0]),
            "mood": random.randrange(0,5),
            "notes": random.choice(["Focused", "Distracted", "Great session", "Tired"])
        })
    p.write_text(json.dumps(mock, indent=2))

def generate_schedule(weekly_stats):
    """
    Simple heuristic schedule generator:
     - Find user's average productive window (mocked)
     - Output 5 study blocks for next 7 days
    """
    schedule = []
    base = datetime.now().replace(hour=18, minute=0, second=0, microsecond=0)
    for d in range(7):
        day = base + timedelta(days=d)
        num_blocks = random.choice([1,2,3])
        blocks = []
        for b in range(num_blocks):
            start = day + timedelta(minutes=b*90)
            length = random.choice([25,45,60])
            blocks.append({
                "start": start.isoformat(),
                "duration": length,
                "subject": random.choice(["DSA","Math","Project","Revision"])
            })
        schedule.append({"date": day.date().isoformat(), "blocks": blocks})
    return schedule
