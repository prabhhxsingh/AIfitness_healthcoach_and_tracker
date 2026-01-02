from flask import Flask, render_template, request, jsonify
from utils.diet_generator import generate_diet_plan
from utils.workout_generator import get_workout_plan
from utils.chatbot_api import ask_fitness_bot
from utils.progress_tracker import save_progress, get_progress, get_today, get_weekly_data, _load_data
import random
from datetime import datetime

app = Flask(__name__)

@app.context_processor
def inject_globals():
    return {"current_year": datetime.utcnow().year}

# 🏠 Home Page
@app.route('/')
def home():
    return render_template('index.html')

# 📋 Dashboard Page
@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')

# 🧠 Generate Diet + Workout Plan + Random Fitness Tip
@app.route('/generate_plan', methods=['POST'])
def generate_plan():
    data = request.form
    diet = generate_diet_plan(
        float(data['weight']),
        float(data['height']),
        int(data['age']),
        data['gender'],
        data['goal']
    )
    workout = get_workout_plan(data['goal'])

    # 💡 Fitness Tips (rotates randomly)
    tips = [
        "Stay consistent — progress takes time, not perfection!",
        "Drink at least 3 liters of water daily for better recovery.",
        "Don’t skip warm-ups — it prevents injury and improves performance.",
        "Add more whole foods like oats, eggs, and greens to your diet.",
        "Sleep 7-8 hours daily — that’s when your muscles grow!",
        "Track your progress weekly to stay motivated!",
        "Never train on an empty stomach — fuel your body right!",
        "Mix strength and cardio workouts for balanced fitness.",
        "Take short walks after meals to boost digestion.",
        "Remember: Rest days are part of training, not skipping it!"
    ]

    tip = random.choice(tips)
    return render_template('diet.html', diet=diet, workout=workout, tip=tip)

# 💬 Chatbot Endpoint
@app.route('/chatbot', methods=['POST'])
def chatbot():
    user_message = request.form['message']
    reply = ask_fitness_bot(user_message)
    return {"response": reply}

# 📅 Daily Progress Tracker Page
@app.route('/progress')
def progress_page():
    today = get_today()
    data = get_progress(today)

    # Load the last saved entry (if exists)
    all_data = _load_data()
    last_entry = None
    if all_data:
        last_date = sorted(all_data.keys())[-1]
        last_entry = all_data[last_date]

    return render_template('progress.html', data=data, today=today, last_entry=last_entry)

# 💾 Save Daily Progress
@app.route('/save_progress', methods=['POST'])
def save_progress_route():
    date = get_today()
    meals = request.form.get('meals', '')
    workout_done = request.form.get('workout_done', 'off') == 'on'
    water = request.form.get('water', 0)
    sleep = request.form.get('sleep', 0)

    save_progress(date, meals, workout_done, water, sleep)

    all_data = _load_data()
    last_date = sorted(all_data.keys())[-1]
    last_entry = all_data[last_date]

    return render_template('progress.html', data=get_progress(date), today=date, last_entry=last_entry, success=True)

# 📈 Weekly Data (for Charts)
@app.route('/weekly_data')
def weekly_data():
    data = get_weekly_data()
    return jsonify(data)

if __name__ == '__main__':
    app.run(debug=True)
