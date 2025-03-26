def calculate_bmi(height_cm, weight_kg):
    """
    Calculate Body Mass Index (BMI)
    
    Parameters:
    -----------
    height_cm : float
        Height in centimeters
    weight_kg : float
        Weight in kilograms
        
    Returns:
    --------
    float
        BMI value
    """
    # Convert height from cm to m
    height_m = height_cm / 100
    
    # Calculate BMI: weight (kg) / height^2 (m^2)
    if height_m > 0:
        bmi = weight_kg / (height_m * height_m)
    else:
        bmi = 0
    
    return bmi

def calculate_calorie_needs(age, gender, weight_kg, height_cm, activity_level):
    """
    Calculate estimated daily calorie needs
    
    Parameters:
    -----------
    age : int
        Age in years
    gender : str
        Gender ('Male' or 'Female')
    weight_kg : float
        Weight in kilograms
    height_cm : float
        Height in centimeters
    activity_level : str
        Activity level descriptor
        
    Returns:
    --------
    int
        Estimated daily calorie needs
    """
    # Calculate Basal Metabolic Rate (BMR) using the Mifflin-St Jeor equation
    if gender == "Male":
        bmr = 10 * weight_kg + 6.25 * height_cm - 5 * age + 5
    else:  # Female
        bmr = 10 * weight_kg + 6.25 * height_cm - 5 * age - 161
    
    # Apply activity multiplier
    activity_multipliers = {
        "Sedentary": 1.2,  # Little or no exercise
        "Lightly Active": 1.375,  # Light exercise/sports 1-3 days/week
        "Moderately Active": 1.55,  # Moderate exercise/sports 3-5 days/week
        "Very Active": 1.725,  # Hard exercise/sports 6-7 days/week
        "Extremely Active": 1.9  # Very hard exercise, physical job or training twice a day
    }
    
    multiplier = activity_multipliers.get(activity_level, 1.2)  # Default to sedentary if not found
    
    # Calculate total calorie needs
    calorie_needs = int(bmr * multiplier)
    
    return calorie_needs

def calculate_macronutrient_ranges(calorie_needs, health_conditions=None):
    """
    Calculate recommended macronutrient ranges based on calorie needs and health conditions
    
    Parameters:
    -----------
    calorie_needs : int
        Daily calorie needs
    health_conditions : list
        List of health conditions
        
    Returns:
    --------
    dict
        Recommended macronutrient ranges
    """
    if health_conditions is None:
        health_conditions = []
    
    # Default macronutrient distributions (as percentage of total calories)
    if "diabetes" in health_conditions:
        carb_percent = (0.4, 0.45)  # 40-45% for diabetes
        protein_percent = (0.2, 0.3)  # 20-30% for diabetes
    elif "heart_disease" in health_conditions:
        carb_percent = (0.45, 0.55)  # 45-55% for heart disease
        protein_percent = (0.15, 0.25)  # 15-25% for heart disease
    else:
        carb_percent = (0.45, 0.65)  # 45-65% for general population
        protein_percent = (0.15, 0.25)  # 15-25% for general population
    
    fat_percent_low = 1 - carb_percent[1] - protein_percent[1]  # Remaining percentage (minimum)
    fat_percent_high = 1 - carb_percent[0] - protein_percent[0]  # Remaining percentage (maximum)
    
    # Calculate gram ranges
    carb_grams_low = round((calorie_needs * carb_percent[0]) / 4)
    carb_grams_high = round((calorie_needs * carb_percent[1]) / 4)
    
    protein_grams_low = round((calorie_needs * protein_percent[0]) / 4)
    protein_grams_high = round((calorie_needs * protein_percent[1]) / 4)
    
    fat_grams_low = round((calorie_needs * fat_percent_low) / 9)
    fat_grams_high = round((calorie_needs * fat_percent_high) / 9)
    
    return {
        "carbs": {
            "percent": f"{int(carb_percent[0] * 100)}-{int(carb_percent[1] * 100)}%",
            "grams": f"{carb_grams_low}-{carb_grams_high}g"
        },
        "protein": {
            "percent": f"{int(protein_percent[0] * 100)}-{int(protein_percent[1] * 100)}%",
            "grams": f"{protein_grams_low}-{protein_grams_high}g"
        },
        "fat": {
            "percent": f"{int(fat_percent_low * 100)}-{int(fat_percent_high * 100)}%",
            "grams": f"{fat_grams_low}-{fat_grams_high}g"
        }
    }

def generate_meal_plan(recommendations, meal_count=3):
    """
    Generate a daily meal plan based on recommendations and meal count
    
    Parameters:
    -----------
    recommendations : list
        List of food recommendations
    meal_count : int
        Number of meals per day
        
    Returns:
    --------
    dict
        Meal plan with breakfast, lunch, dinner, and snacks
    """
    meal_plan = {
        "breakfast": None,
        "lunch": None,
        "dinner": None,
        "snacks": []
    }
    
    # Find a breakfast option
    breakfast_options = [r for r in recommendations if r["meal_type"] == "Breakfast"]
    if breakfast_options:
        meal_plan["breakfast"] = breakfast_options[0]
    
    # Find a lunch option
    lunch_options = [r for r in recommendations if r["meal_type"] == "Lunch"]
    if lunch_options:
        meal_plan["lunch"] = lunch_options[0]
    
    # Find a dinner option
    dinner_options = [r for r in recommendations if r["meal_type"] == "Dinner"]
    if dinner_options:
        meal_plan["dinner"] = dinner_options[0]
    
    # Add snacks if meal count > 3
    if meal_count > 3:
        snack_options = [r for r in recommendations if r["meal_type"] == "Snack"]
        meal_plan["snacks"] = snack_options[:meal_count - 3]
    
    return meal_plan
