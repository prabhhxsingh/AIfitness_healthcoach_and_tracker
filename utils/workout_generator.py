# utils/workout_generator.py
# __define-ocg__ AI Fitness Coach - Smart Workout Generator

def get_workout_plan(goal):
    """
    Returns a personalized workout plan based on user's goal.
    """
    if goal == "muscle_gain":
        return {
            "Workout Type": "Strength Training Split",
            "Routine": [
                "Day 1: Chest & Triceps – Bench Press, Push-ups, Dips",
                "Day 2: Back & Biceps – Pull-ups, Deadlift, Dumbbell Rows",
                "Day 3: Legs – Squats, Lunges, Leg Press",
                "Day 4: Shoulders & Core – Overhead Press, Plank, Crunches",
                "Day 5: Active Rest – Yoga or Walking"
            ],
            "Rest Days": "2 rest days per week for recovery"
        }

    elif goal == "weight_loss":
        return {
            "Workout Type": "Cardio + HIIT Training",
            "Routine": [
                "Day 1: 30-min Jog + 10 Burpees + 20 Jumping Jacks",
                "Day 2: Cycling (45 mins) + Plank (3 sets)",
                "Day 3: HIIT – 20 min sprint & squat circuit",
                "Day 4: Restorative Yoga",
                "Day 5: Jump Rope (100 reps) + Push-ups + Mountain Climbers"
            ],
            "Rest Days": "1-2 active recovery days"
        }

    else:  # Maintain
        return {
            "Workout Type": "Balanced Fitness Routine",
            "Routine": [
                "Day 1: 30-min Cardio + Light Weights",
                "Day 2: Yoga & Core Stretching",
                "Day 3: Bodyweight Strength Circuit",
                "Day 4: Cycling or Brisk Walk",
                "Day 5: Full Body Flexibility & Balance"
            ],
            "Rest Days": "2 light recovery days"
        }
# utils/workout_generator.py

def get_workout_plan(goal):
    workouts = {
        "weight_loss": {
            "Workout Type": "Cardio + HIIT",
            "Routine": [
                {"name": "Jumping Jacks", "video": "https://media.tenor.com/0h6qz9sY6rUAAAAC/jumping-jacks.gif"},
                {"name": "Mountain Climbers", "video": "https://media.tenor.com/DxvxK3pKMZ4AAAAC/mountain-climber.gif"},
                {"name": "Burpees", "video": "https://media.tenor.com/eo6e3GihS1MAAAAd/burpees.gif"}
            ],
            "Rest Days": "Sunday"
        },
        "muscle_gain": {
            "Workout Type": "Strength Training",
            "Routine": [
                {"name": "Push Ups", "video": "https://media.tenor.com/bM4y7qRuZ8gAAAAC/push-up.gif"},
                {"name": "Squats", "video": "https://media.tenor.com/8Q2qRCqvFIEAAAAC/squats.gif"},
                {"name": "Bicep Curls", "video": "https://media.tenor.com/Gc4_KJ9v8H4AAAAC/bicep-curl-dumbbell.gif"}
            ],
            "Rest Days": "Saturday & Sunday"
        },
        "maintain": {
            "Workout Type": "Balanced Routine",
            "Routine": [
                {"name": "Plank", "video": "https://media.tenor.com/ZvK3f3hMij8AAAAC/plank-exercise.gif"},
                {"name": "Lunges", "video": "https://media.tenor.com/Nxv2GfKxJ4IAAAAC/lunges.gif"}
            ],
            "Rest Days": "Sunday"
        }
    }

    return workouts.get(goal, workouts["maintain"])# utils/workout_generator.py

def get_workout_plan(goal):
    workouts = {
        "weight_loss": {
            "Workout Type": "Cardio + HIIT",
            "Routine": [
                {"name": "Jumping Jacks", "video": "https://media.tenor.com/0h6qz9sY6rUAAAAC/jumping-jacks.gif"},
                {"name": "Mountain Climbers", "video": "https://media.tenor.com/DxvxK3pKMZ4AAAAC/mountain-climber.gif"},
                {"name": "Burpees", "video": "https://media.tenor.com/eo6e3GihS1MAAAAd/burpees.gif"}
            ],
            "Rest Days": "Sunday"
        },
        "muscle_gain": {
            "Workout Type": "Strength Training",
            "Routine": [
                {"name": "Push Ups", "video": "https://media.tenor.com/bM4y7qRuZ8gAAAAC/push-up.gif"},
                {"name": "Squats", "video": "https://media.tenor.com/8Q2qRCqvFIEAAAAC/squats.gif"},
                {"name": "Bicep Curls", "video": "https://media.tenor.com/Gc4_KJ9v8H4AAAAC/bicep-curl-dumbbell.gif"}
            ],
            "Rest Days": "Saturday & Sunday"
        },
        "maintain": {
            "Workout Type": "Balanced Routine",
            "Routine": [
                {"name": "Plank", "video": "https://media.tenor.com/ZvK3f3hMij8AAAAC/plank-exercise.gif"},
                {"name": "Lunges", "video": "https://media.tenor.com/Nxv2GfKxJ4IAAAAC/lunges.gif"}
            ],
            "Rest Days": "Sunday"
        }
    }

    return workouts.get(goal, workouts["maintain"])
