# utils/progress_tracker.py
import json, os
from datetime import datetime, timedelta

DATA_FILE = "progress_data.json"

def get_today():
    return datetime.now().strftime("%Y-%m-%d")

def _load_data():
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r") as f:
                return json.load(f)
        except json.JSONDecodeError:
            return {}
    return {}

def _save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=2)

def save_progress(date, meals, workout_done, water, sleep):
    data = _load_data()
    data[date] = {
        "meals": meals,
        "workout_done": bool(workout_done),
        "water": float(water),
        "sleep": float(sleep)
    }
    _save_data(data)

def get_progress(date):
    data = _load_data()
    return data.get(date, {"meals": "", "workout_done": False, "water": 0, "sleep": 0})

def get_weekly_data():
    data = _load_data()

    # 💡 Add sample data if file empty
    if not data:
        today = datetime.now()
        for i in range(7):
            day = today - timedelta(days=i)
            date = day.strftime("%Y-%m-%d")
            data[date] = {
                "workout_done": i % 2 == 0,
                "water": round(2 + i * 0.2, 1),
                "sleep": round(6.5 + (i % 3) * 0.5, 1),
                "meals": "Oats, Eggs, Chicken, Salad"
            }
        _save_data(data)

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
    return list(reversed(week))
