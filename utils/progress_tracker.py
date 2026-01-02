# utils/progress_tracker.py
# __define-ocg__ Daily Progress Tracker Logic (Fixed JSON handling)

import json
import os
from datetime import datetime, timedelta

DATA_FILE = "progress_data.json"

def get_today():
    return datetime.now().strftime("%Y-%m-%d")

def load_data():
    """Load progress data from JSON file."""
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            try:
                return json.load(f)
            except json.JSONDecodeError:
                return {}
    return {}

def save_data(data):
    """Save progress data to JSON file."""
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=2)

def save_progress(date, meals, workout_done, water, sleep):
    """Save a single day of progress."""
    data = load_data()
    data[date] = {
        "meals": meals,
        "workout_done": bool(workout_done),
        "water": float(water),
        "sleep": float(sleep)
    }
    save_data(data)

def get_progress(date):
    """Get data for a specific date."""
    data = load_data()
    return data.get(date, {"meals": "", "workout_done": False, "water": 0, "sleep": 0})

def get_weekly_data():
    """Return the last 7 days of data in JSON-friendly format."""
    data = load_data()
    today = datetime.now()
    week = []

    for i in range(7):
        day = today - timedelta(days=i)
        date = day.strftime("%Y-%m-%d")
        entry = data.get(date, {"workout_done": False, "water": 0, "sleep": 0})
        week.append({
            "date": date,
            "workout_done": 1 if entry["workout_done"] else 0,
            "water": float(entry["water"]),
            "sleep": float(entry["sleep"])
        })

    # Flask jsonify can now safely use this
    return list(reversed(week))
