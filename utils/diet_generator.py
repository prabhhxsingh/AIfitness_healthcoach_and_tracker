# utils/diet_generator.py
# __define-ocg__ AI Fitness Coach - Smarter Diet Generator with BMI & Health Metrics

def generate_diet_plan(weight, height, age, gender, goal):
    """
    Generates a realistic diet plan based on user's physical details and goal.
    Includes BMI calculation and health status feedback.
    """

    # --- Calculate BMI ---
    height_m = height / 100
    bmi = round(weight / (height_m ** 2), 2)

    # --- Determine Health Status ---
    if bmi < 18.5:
        health_status = "Underweight"
    elif 18.5 <= bmi < 24.9:
        health_status = "Normal weight"
    elif 25 <= bmi < 29.9:
        health_status = "Overweight"
    else:
        health_status = "Obese"

    # --- Calculate Basal Metabolic Rate (BMR) ---
    if gender.lower() == 'male':
        bmr = 10 * weight + 6.25 * height - 5 * age + 5
    else:
        bmr = 10 * weight + 6.25 * height - 5 * age - 161

    # --- Adjust calories based on goal ---
    if goal == "weight_loss":
        calories = bmr - 400
    elif goal == "muscle_gain":
        calories = bmr + 400
    else:  # maintenance
        calories = bmr

    # --- Macronutrient distribution ---
    protein = round((1.6 if goal == "muscle_gain" else 1.2) * weight)
    fats = round((0.8 if goal == "weight_loss" else 1.0) * weight)
    carbs = round((calories - ((protein * 4) + (fats * 9))) / 4)

    # --- Suggested meal structure ---
    if goal == "weight_loss":
        meals = [
            "Breakfast: Oatmeal with almonds & eggs",
            "Lunch: Grilled chicken, brown rice, and veggies",
            "Snack: Greek yogurt with berries",
            "Dinner: Fish or paneer with salad and olive oil"
        ]
    elif goal == "muscle_gain":
        meals = [
            "Breakfast: Peanut butter toast & banana shake",
            "Lunch: Chicken breast, quinoa, and avocado",
            "Snack: Protein smoothie with oats",
            "Dinner: Paneer/Tofu with rice & veggies"
        ]
    else:  # maintenance
        meals = [
            "Breakfast: Smoothie with oats, fruit, and seeds",
            "Lunch: Dal, rice, veggies, and salad",
            "Snack: Nuts & fruit",
            "Dinner: Balanced roti, sabzi, and lentils"
        ]

    # --- Generate personalized health advice ---
    if health_status == "Underweight":
        advice = "⚠️ You are underweight. Focus on calorie-dense, high-protein meals."
    elif health_status == "Normal weight":
        advice = "✅ You’re in a healthy range! Maintain balance with regular exercise."
    elif health_status == "Overweight":
        advice = "⚠️ You’re slightly overweight. Incorporate cardio and cut sugar intake."
    else:
        advice = "🚨 You are in the obese range. Prioritize portion control and daily movement."

    # --- Final output dictionary ---
    return {
        "BMI": bmi,
        "Health Status": health_status,
        "Calories": round(calories),
        "Protein": protein,
        "Carbs": carbs,
        "Fats": fats,
        "Meals": meals,
        "Advice": advice
    }
