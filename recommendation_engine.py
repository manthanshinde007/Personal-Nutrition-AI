import random
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def generate_recommendations(profile, health_data, dietary_prefs):
    """
    Generate personalized food recommendations based on user profile, health data, and dietary preferences.
    
    Parameters:
    -----------
    profile : dict
        User profile information
    health_data : dict
        User health data including conditions
    dietary_prefs : dict
        User dietary preferences and restrictions
    
    Returns:
    --------
    list
        List of recommended meals with nutritional information
    """
    # Base recommendations (these would normally come from a database)
    # We're creating mock recommendations based on health conditions and preferences
    base_recommendations = get_base_recommendations()
    
    # Filter based on diet type
    diet_type = dietary_prefs.get("diet_type", "Standard/No Restriction")
    filtered_recommendations = filter_by_diet_type(base_recommendations, diet_type)
    
    # Filter based on avoided foods
    avoided_foods = dietary_prefs.get("avoided_foods", "").lower().split(",")
    avoided_foods = [food.strip() for food in avoided_foods if food.strip()]
    
    if avoided_foods:
        filtered_recommendations = [
            rec for rec in filtered_recommendations 
            if not any(avoided in rec["name"].lower() or 
                      any(avoided in ing.lower() for ing in rec["ingredients"]) 
                      for avoided in avoided_foods)
        ]
    
    # Apply health condition filters
    if health_data.get("has_diabetes", False):
        filtered_recommendations = filter_for_diabetes(filtered_recommendations)
    
    if health_data.get("has_heart_disease", False):
        filtered_recommendations = filter_for_heart_disease(filtered_recommendations)
    
    # Sort by relevance to preferred foods
    preferred_foods = dietary_prefs.get("preferred_foods", "").lower().split(",")
    preferred_foods = [food.strip() for food in preferred_foods if food.strip()]
    
    if preferred_foods:
        filtered_recommendations = sort_by_preferred_foods(filtered_recommendations, preferred_foods)
    
    # Ensure recommendations align with macro preferences
    carb_preference = dietary_prefs.get("carb_preference", "Moderate")
    protein_preference = dietary_prefs.get("protein_preference", "Moderate")
    
    filtered_recommendations = adjust_for_macro_preferences(filtered_recommendations, carb_preference, protein_preference)
    
    # Add personalized recommendation reasons
    for rec in filtered_recommendations:
        rec["recommendation_reason"] = generate_recommendation_reason(rec, profile, health_data, dietary_prefs)
    
    # Return a subset of the filtered recommendations to avoid overwhelming the user
    if len(filtered_recommendations) > 10:
        # Get a mix of meal types
        breakfast = [r for r in filtered_recommendations if r["meal_type"] == "Breakfast"][:3]
        lunch = [r for r in filtered_recommendations if r["meal_type"] == "Lunch"][:3]
        dinner = [r for r in filtered_recommendations if r["meal_type"] == "Dinner"][:3]
        snacks = [r for r in filtered_recommendations if r["meal_type"] == "Snack"][:2]
        
        return breakfast + lunch + dinner + snacks
    
    return filtered_recommendations

def get_base_recommendations():
    """
    Get base food recommendations
    
    In a real implementation, this would pull from a database of recipes
    with nutritional information. For this demo, we're using a hardcoded list.
    """
    return [
        {
            "name": "Greek Yogurt with Berries and Nuts",
            "description": "Creamy Greek yogurt topped with mixed berries and a sprinkle of nuts for protein and healthy fats.",
            "meal_type": "Breakfast",
            "ingredients": [
                "1 cup plain Greek yogurt",
                "1/2 cup mixed berries (strawberries, blueberries, raspberries)",
                "1 tbsp honey or maple syrup (optional)",
                "2 tbsp chopped walnuts or almonds",
                "1 tsp chia seeds"
            ],
            "instructions": [
                "Add Greek yogurt to a bowl",
                "Top with mixed berries",
                "Drizzle with honey or maple syrup if desired",
                "Sprinkle with nuts and chia seeds"
            ],
            "calories": 280,
            "protein": 22,
            "fat": 12,
            "carbs": 24,
            "fiber": 5,
            "sugar": 18,
            "health_tags": ["High protein", "Low glycemic index", "Heart healthy", "Good for diabetes"]
        },
        {
            "name": "Overnight Oats with Chia Seeds",
            "description": "Fiber-rich oats soaked overnight with chia seeds, milk, and flavored with cinnamon and fruit.",
            "meal_type": "Breakfast",
            "ingredients": [
                "1/2 cup rolled oats",
                "1 tbsp chia seeds",
                "3/4 cup unsweetened almond milk or regular milk",
                "1/2 tsp cinnamon",
                "1 tbsp maple syrup or honey (optional)",
                "1/2 apple, diced",
                "1 tbsp chopped nuts"
            ],
            "instructions": [
                "Combine oats, chia seeds, milk, cinnamon, and sweetener in a jar or container",
                "Stir well and refrigerate overnight",
                "In the morning, top with diced apple and nuts",
                "Add more milk if needed for desired consistency"
            ],
            "calories": 310,
            "protein": 10,
            "fat": 9,
            "carbs": 49,
            "fiber": 9,
            "sugar": 15,
            "health_tags": ["High fiber", "Slow-release carbs", "Heart healthy"]
        },
        {
            "name": "Veggie Omelette with Whole Grain Toast",
            "description": "Protein-packed egg omelette with vegetables served with whole grain toast for a balanced breakfast.",
            "meal_type": "Breakfast",
            "ingredients": [
                "2 large eggs",
                "1/4 cup diced bell peppers",
                "1/4 cup diced onions",
                "1/2 cup spinach, chopped",
                "1 oz low-fat cheese (optional)",
                "1 slice whole grain bread",
                "1 tsp olive oil",
                "Salt and pepper to taste"
            ],
            "instructions": [
                "Heat olive oil in a non-stick pan over medium heat",
                "Sauté vegetables until softened",
                "Beat eggs in a bowl, season with salt and pepper",
                "Pour eggs over vegetables in the pan",
                "Cook until eggs are set, fold in half",
                "Toast whole grain bread and serve alongside omelette"
            ],
            "calories": 290,
            "protein": 20,
            "fat": 16,
            "carbs": 15,
            "fiber": 3,
            "sugar": 2,
            "health_tags": ["High protein", "Low carb", "Heart healthy", "Good for diabetes"]
        },
        {
            "name": "Quinoa Breakfast Bowl",
            "description": "Protein-rich quinoa breakfast bowl with fruit and nuts for a nutrient-dense start to the day.",
            "meal_type": "Breakfast",
            "ingredients": [
                "1/2 cup cooked quinoa",
                "3/4 cup unsweetened almond milk or regular milk",
                "1/2 banana, sliced",
                "1/4 cup berries",
                "1 tbsp almond butter",
                "1 tsp honey (optional)",
                "1/4 tsp cinnamon"
            ],
            "instructions": [
                "Warm cooked quinoa with milk in a small pot",
                "Transfer to a bowl and top with sliced banana and berries",
                "Drizzle with almond butter and honey if using",
                "Sprinkle with cinnamon"
            ],
            "calories": 320,
            "protein": 10,
            "fat": 11,
            "carbs": 45,
            "fiber": 7,
            "sugar": 14,
            "health_tags": ["Whole grain", "Heart healthy", "Good for diabetes"]
        },
        {
            "name": "Mediterranean Grilled Chicken Salad",
            "description": "Grilled chicken breast with a variety of vegetables, olives, and feta, dressed with olive oil and lemon.",
            "meal_type": "Lunch",
            "ingredients": [
                "4 oz grilled chicken breast, sliced",
                "2 cups mixed greens",
                "1/4 cup cucumber, diced",
                "1/4 cup cherry tomatoes, halved",
                "2 tbsp red onion, thinly sliced",
                "5 kalamata olives, pitted and halved",
                "1 tbsp feta cheese, crumbled",
                "1 tbsp olive oil",
                "1/2 lemon, juiced",
                "1 tsp dried oregano",
                "Salt and pepper to taste"
            ],
            "instructions": [
                "Combine mixed greens, cucumber, tomatoes, and red onion in a bowl",
                "Add sliced grilled chicken, olives, and feta cheese",
                "Whisk together olive oil, lemon juice, oregano, salt, and pepper",
                "Drizzle dressing over the salad and toss gently to combine"
            ],
            "calories": 320,
            "protein": 30,
            "fat": 18,
            "carbs": 10,
            "fiber": 3,
            "sugar": 4,
            "health_tags": ["High protein", "Low carb", "Heart healthy", "Mediterranean diet"]
        },
        {
            "name": "Lentil and Vegetable Soup",
            "description": "Hearty lentil soup with vegetables and herbs, providing plant-based protein and fiber.",
            "meal_type": "Lunch",
            "ingredients": [
                "1/2 cup cooked lentils",
                "1/4 cup carrots, diced",
                "1/4 cup celery, diced",
                "1/4 cup onion, diced",
                "1 clove garlic, minced",
                "2 cups vegetable broth (low sodium)",
                "1/2 cup spinach, chopped",
                "1 tbsp olive oil",
                "1/2 tsp cumin",
                "1/2 tsp thyme",
                "1 bay leaf",
                "Salt and pepper to taste"
            ],
            "instructions": [
                "Heat olive oil in a pot over medium heat",
                "Add onion, carrots, and celery, sauté until softened",
                "Add garlic and cook for another minute",
                "Add lentils, vegetable broth, cumin, thyme, and bay leaf",
                "Bring to a boil, then reduce heat and simmer for 20 minutes",
                "Add spinach in the last 5 minutes of cooking",
                "Remove bay leaf before serving"
            ],
            "calories": 250,
            "protein": 15,
            "fat": 7,
            "carbs": 35,
            "fiber": 15,
            "sugar": 5,
            "health_tags": ["High fiber", "Plant protein", "Heart healthy", "Low glycemic index"]
        },
        {
            "name": "Turkey and Avocado Wrap",
            "description": "Lean turkey with avocado, vegetables, and hummus in a whole grain wrap.",
            "meal_type": "Lunch",
            "ingredients": [
                "1 whole grain tortilla",
                "3 oz sliced turkey breast (low sodium)",
                "1/4 avocado, sliced",
                "1/4 cup cucumber, sliced",
                "1/4 cup shredded carrots",
                "1/4 cup lettuce, chopped",
                "2 tbsp hummus",
                "1 tsp Dijon mustard (optional)"
            ],
            "instructions": [
                "Spread hummus and mustard over the tortilla",
                "Layer turkey, avocado, cucumber, carrots, and lettuce",
                "Fold in the sides of the tortilla and roll up tightly",
                "Cut in half to serve"
            ],
            "calories": 330,
            "protein": 25,
            "fat": 12,
            "carbs": 35,
            "fiber": 8,
            "sugar": 3,
            "health_tags": ["Lean protein", "Healthy fats", "Whole grain", "Good for diabetes"]
        },
        {
            "name": "Quinoa and Roasted Vegetable Bowl",
            "description": "Protein-rich quinoa with a colorful medley of roasted vegetables and a light dressing.",
            "meal_type": "Lunch",
            "ingredients": [
                "1/2 cup cooked quinoa",
                "1 cup mixed vegetables (bell peppers, zucchini, broccoli)",
                "1/2 tbsp olive oil for roasting",
                "1 oz feta cheese (optional)",
                "1 tbsp pumpkin seeds",
                "For dressing: 1 tsp olive oil, 1 tsp lemon juice, 1/2 tsp herbs",
                "Salt and pepper to taste"
            ],
            "instructions": [
                "Preheat oven to 400°F (200°C)",
                "Toss vegetables with olive oil, salt, and pepper",
                "Roast vegetables for 20-25 minutes until tender",
                "Place cooked quinoa in a bowl and top with roasted vegetables",
                "Sprinkle with feta cheese and pumpkin seeds",
                "Combine dressing ingredients and drizzle over the bowl"
            ],
            "calories": 340,
            "protein": 12,
            "fat": 15,
            "carbs": 40,
            "fiber": 9,
            "sugar": 5,
            "health_tags": ["Whole grain", "Plant-based", "Heart healthy", "Good for diabetes"]
        },
        {
            "name": "Baked Salmon with Roasted Vegetables",
            "description": "Omega-3 rich salmon fillet with a variety of colorful roasted vegetables.",
            "meal_type": "Dinner",
            "ingredients": [
                "4 oz salmon fillet",
                "1 cup mixed vegetables (broccoli, carrots, Brussels sprouts)",
                "1/2 cup sweet potato, cubed",
                "1 tbsp olive oil",
                "1 clove garlic, minced",
                "1 tsp lemon zest",
                "1/2 lemon, juiced",
                "1 tsp fresh dill or parsley, chopped",
                "Salt and pepper to taste"
            ],
            "instructions": [
                "Preheat oven to 400°F (200°C)",
                "Toss vegetables and sweet potato with 1/2 tbsp olive oil, salt, and pepper",
                "Spread on a baking sheet and roast for 15 minutes",
                "Mix remaining olive oil with garlic, lemon zest, and herbs",
                "Place salmon on the baking sheet with vegetables",
                "Brush salmon with the olive oil mixture",
                "Roast for another 12-15 minutes until salmon is cooked through",
                "Squeeze lemon juice over everything before serving"
            ],
            "calories": 350,
            "protein": 28,
            "fat": 18,
            "carbs": 20,
            "fiber": 6,
            "sugar": 5,
            "health_tags": ["Omega-3 fatty acids", "Heart healthy", "High protein", "Good for diabetes"]
        },
        {
            "name": "Turkey and Vegetable Stir-Fry with Brown Rice",
            "description": "Lean ground turkey with a colorful array of vegetables in a light stir-fry sauce, served over brown rice.",
            "meal_type": "Dinner",
            "ingredients": [
                "3 oz lean ground turkey",
                "1 cup mixed vegetables (bell peppers, broccoli, snap peas, carrots)",
                "1/2 cup cooked brown rice",
                "1 clove garlic, minced",
                "1/2 tbsp low-sodium soy sauce",
                "1/2 tbsp rice vinegar",
                "1/2 tsp ginger, grated",
                "1 tsp sesame oil",
                "1 tsp olive oil",
                "1 tbsp green onions, chopped",
                "1 tsp sesame seeds (optional)"
            ],
            "instructions": [
                "Heat olive oil in a large pan or wok over medium-high heat",
                "Add ground turkey and cook until browned",
                "Add garlic and ginger, cook for 30 seconds",
                "Add vegetables and stir-fry until crisp-tender",
                "Mix soy sauce and rice vinegar, add to the pan",
                "Stir to combine and cook for another minute",
                "Drizzle with sesame oil and sprinkle with green onions and sesame seeds",
                "Serve over brown rice"
            ],
            "calories": 330,
            "protein": 25,
            "fat": 12,
            "carbs": 30,
            "fiber": 5,
            "sugar": 4,
            "health_tags": ["Lean protein", "Whole grain", "Low sodium", "Good for diabetes"]
        },
        {
            "name": "Vegetarian Chili with Quinoa",
            "description": "Hearty plant-based chili with beans, vegetables, and quinoa for a protein-rich meal.",
            "meal_type": "Dinner",
            "ingredients": [
                "1/2 cup kidney beans, cooked",
                "1/2 cup black beans, cooked",
                "1/4 cup quinoa, cooked",
                "1/2 cup diced tomatoes (canned, low sodium)",
                "1/4 cup onion, diced",
                "1/4 cup bell pepper, diced",
                "1 clove garlic, minced",
                "1/2 tbsp olive oil",
                "1 tsp cumin",
                "1 tsp chili powder",
                "1/2 tsp paprika",
                "1/4 cup vegetable broth (low sodium)",
                "1 tbsp cilantro, chopped (optional)",
                "1 tbsp plain Greek yogurt (optional topping)"
            ],
            "instructions": [
                "Heat olive oil in a pot over medium heat",
                "Add onion and bell pepper, sauté until softened",
                "Add garlic and cook for another minute",
                "Add spices and stir for 30 seconds",
                "Add diced tomatoes, beans, quinoa, and vegetable broth",
                "Bring to a simmer and cook for 15-20 minutes",
                "Garnish with cilantro and a dollop of Greek yogurt if desired"
            ],
            "calories": 340,
            "protein": 18,
            "fat": 8,
            "carbs": 50,
            "fiber": 16,
            "sugar": 6,
            "health_tags": ["Plant protein", "High fiber", "Heart healthy", "Low glycemic index"]
        },
        {
            "name": "Herb-Baked Chicken with Roasted Root Vegetables",
            "description": "Herb-seasoned chicken breast with a medley of roasted root vegetables for a comforting dinner.",
            "meal_type": "Dinner",
            "ingredients": [
                "4 oz chicken breast",
                "1/2 cup sweet potatoes, cubed",
                "1/4 cup carrots, chopped",
                "1/4 cup parsnips, chopped",
                "1/4 cup turnips, chopped",
                "1 tbsp olive oil",
                "1 tsp dried thyme",
                "1/2 tsp dried rosemary",
                "1/2 tsp garlic powder",
                "Salt and pepper to taste"
            ],
            "instructions": [
                "Preheat oven to 400°F (200°C)",
                "Toss root vegetables with half the olive oil, salt, and pepper",
                "Spread vegetables on a baking sheet and roast for 15 minutes",
                "Mix herbs, garlic powder, salt, and pepper with remaining olive oil",
                "Rub herb mixture over chicken breast",
                "Add chicken to the baking sheet with vegetables",
                "Roast for another 20-25 minutes until chicken is cooked through",
                "Let chicken rest for 5 minutes before slicing"
            ],
            "calories": 320,
            "protein": 28,
            "fat": 12,
            "carbs": 25,
            "fiber": 5,
            "sugar": 8,
            "health_tags": ["Lean protein", "Low glycemic index", "Good for diabetes"]
        },
        {
            "name": "Apple with Almond Butter",
            "description": "Simple, nutritious snack combining fruit and healthy fats.",
            "meal_type": "Snack",
            "ingredients": [
                "1 medium apple, sliced",
                "1 tbsp almond butter"
            ],
            "instructions": [
                "Slice the apple into wedges",
                "Serve with almond butter for dipping"
            ],
            "calories": 170,
            "protein": 3,
            "fat": 8,
            "carbs": 22,
            "fiber": 5,
            "sugar": 15,
            "health_tags": ["Heart healthy", "Good for diabetes", "Whole fruit"]
        },
        {
            "name": "Hummus with Vegetable Sticks",
            "description": "Protein and fiber-rich hummus served with fresh vegetable sticks.",
            "meal_type": "Snack",
            "ingredients": [
                "1/4 cup hummus",
                "1/2 cup mixed vegetable sticks (carrots, cucumber, bell peppers, celery)"
            ],
            "instructions": [
                "Prepare vegetable sticks by washing and cutting them into even pieces",
                "Serve with hummus for dipping"
            ],
            "calories": 150,
            "protein": 5,
            "fat": 9,
            "carbs": 15,
            "fiber": 6,
            "sugar": 3,
            "health_tags": ["Heart healthy", "Plant protein", "Low glycemic index"]
        },
        {
            "name": "Greek Yogurt with Berries",
            "description": "Protein-packed Greek yogurt with antioxidant-rich berries.",
            "meal_type": "Snack",
            "ingredients": [
                "3/4 cup plain Greek yogurt",
                "1/4 cup mixed berries"
            ],
            "instructions": [
                "Place Greek yogurt in a bowl",
                "Top with mixed berries"
            ],
            "calories": 120,
            "protein": 15,
            "fat": 3,
            "carbs": 10,
            "fiber": 1,
            "sugar": 7,
            "health_tags": ["High protein", "Probiotics", "Low glycemic index"]
        },
        {
            "name": "Trail Mix with Nuts and Seeds",
            "description": "Nutrient-dense mix of nuts, seeds, and a touch of dried fruit.",
            "meal_type": "Snack",
            "ingredients": [
                "1 tbsp almonds",
                "1 tbsp walnuts",
                "1 tsp pumpkin seeds",
                "1 tsp sunflower seeds",
                "1 tsp dried cranberries or raisins"
            ],
            "instructions": [
                "Combine all ingredients in a small container",
                "Mix well and enjoy"
            ],
            "calories": 150,
            "protein": 5,
            "fat": 12,
            "carbs": 8,
            "fiber": 3,
            "sugar": 4,
            "health_tags": ["Heart healthy", "Healthy fats", "Good for diabetes"]
        }
    ]

def filter_by_diet_type(recommendations, diet_type):
    """Filter recommendations by diet type"""
    if diet_type == "Standard/No Restriction":
        return recommendations
    
    filtered = []
    
    for rec in recommendations:
        ingredients_text = " ".join(rec["ingredients"]).lower()
        
        if diet_type == "Vegetarian":
            if not any(meat in ingredients_text for meat in ["chicken", "beef", "pork", "turkey", "salmon", "fish"]):
                filtered.append(rec)
        
        elif diet_type == "Vegan":
            if not any(animal_product in ingredients_text for animal_product in 
                     ["chicken", "beef", "pork", "turkey", "salmon", "fish", "yogurt", "cheese", "milk", "egg"]):
                filtered.append(rec)
        
        elif diet_type == "Pescatarian":
            if not any(meat in ingredients_text for meat in ["chicken", "beef", "pork", "turkey"]):
                filtered.append(rec)
        
        elif diet_type == "Keto":
            if rec["carbs"] < 15 and rec["fat"] > 15:
                filtered.append(rec)
        
        elif diet_type == "Paleo":
            if not any(non_paleo in ingredients_text for non_paleo in 
                     ["grain", "wheat", "quinoa", "rice", "pasta", "bread", "tortilla", "bean", "legume", "dairy"]):
                filtered.append(rec)
        
        elif diet_type == "Mediterranean":
            if "olive oil" in ingredients_text or any(med_food in ingredients_text for med_food in 
                                                    ["fish", "olive", "tomato", "vegetable", "nut", "seed", "herb"]):
                filtered.append(rec)
        
        elif diet_type == "DASH":
            if rec["fat"] < 15 and "low sodium" in ingredients_text:
                filtered.append(rec)
        
        elif diet_type == "Gluten-Free":
            if not any(gluten in ingredients_text for gluten in 
                     ["wheat", "barley", "rye", "bread", "pasta"]):
                filtered.append(rec)
    
    return filtered if filtered else recommendations  # Return original if filter results in empty list

def filter_for_diabetes(recommendations):
    """Apply filters specific to diabetes management"""
    filtered = []
    
    for rec in recommendations:
        # For diabetes, we want to avoid high sugar, prefer lower glycemic index foods
        if rec["sugar"] < 15 and rec["fiber"] >= 3:
            # Calculate carb-to-fiber ratio (lower is better for diabetes)
            if rec["carbs"] > 0 and rec["fiber"] > 0:
                carb_fiber_ratio = rec["carbs"] / rec["fiber"]
                if carb_fiber_ratio < 5:  # Good ratio for diabetes
                    filtered.append(rec)
            else:
                filtered.append(rec)
    
    return filtered if filtered else recommendations

def filter_for_heart_disease(recommendations):
    """Apply filters specific to heart disease management"""
    filtered = []
    
    for rec in recommendations:
        # For heart disease, we want to limit saturated fat and sodium, increase fiber
        if "heart healthy" in rec["health_tags"] or "low sodium" in " ".join(rec["ingredients"]).lower():
            filtered.append(rec)
        elif rec["fat"] < 15 and rec["fiber"] >= 3:
            filtered.append(rec)
    
    return filtered if filtered else recommendations

def sort_by_preferred_foods(recommendations, preferred_foods):
    """Sort recommendations based on preferred foods"""
    # Create a relevance score based on how many preferred foods are in each recommendation
    for rec in recommendations:
        rec_text = rec["name"].lower() + " " + " ".join(rec["ingredients"]).lower()
        relevance_score = sum(1 for food in preferred_foods if food in rec_text)
        rec["relevance_score"] = relevance_score
    
    # Sort by relevance score in descending order
    sorted_recommendations = sorted(recommendations, key=lambda x: x["relevance_score"], reverse=True)
    
    # Remove the temporary relevance score
    for rec in sorted_recommendations:
        if "relevance_score" in rec:
            del rec["relevance_score"]
    
    return sorted_recommendations

def adjust_for_macro_preferences(recommendations, carb_preference, protein_preference):
    """Adjust recommendations based on macronutrient preferences"""
    adjusted = []
    
    for rec in recommendations:
        # Calculate the percentage of calories from each macronutrient
        total_calories = rec["calories"]
        carb_calories = rec["carbs"] * 4
        protein_calories = rec["protein"] * 4
        fat_calories = rec["fat"] * 9
        
        carb_percent = (carb_calories / total_calories) * 100 if total_calories > 0 else 0
        protein_percent = (protein_calories / total_calories) * 100 if total_calories > 0 else 0
        
        # Match with user preferences
        if (carb_preference == "Low" and carb_percent < 30) or \
           (carb_preference == "Moderate" and 30 <= carb_percent <= 50) or \
           (carb_preference == "High" and carb_percent > 50) or \
           (protein_preference == "Low" and protein_percent < 15) or \
           (protein_preference == "Moderate" and 15 <= protein_percent <= 25) or \
           (protein_preference == "High" and protein_percent > 25):
            adjusted.append(rec)
    
    return adjusted if adjusted else recommendations

def generate_recommendation_reason(recommendation, profile, health_data, dietary_prefs):
    """Generate a personalized reason for recommending this meal"""
    reasons = []
    
    # Check for diabetes benefits
    if health_data.get("has_diabetes", False) and any(tag in ["Low glycemic index", "Good for diabetes"] for tag in recommendation["health_tags"]):
        reasons.append("This meal has a low glycemic index, which helps manage blood sugar levels.")
    
    # Check for heart disease benefits
    if health_data.get("has_heart_disease", False) and "Heart healthy" in recommendation["health_tags"]:
        reasons.append("This heart-healthy meal is low in saturated fat and sodium, supporting cardiovascular health.")
    
    # Check for protein content
    if recommendation["protein"] > 15:
        reasons.append(f"With {recommendation['protein']}g of protein, this meal helps maintain muscle mass and promotes satiety.")
    
    # Check for fiber content
    if recommendation["fiber"] > 5:
        reasons.append(f"This meal provides {recommendation['fiber']}g of fiber, supporting digestive health and helping to regulate blood sugar.")
    
    # Check for calorie appropriateness
    target_cals = dietary_prefs.get("calorie_target", 2000)
    meal_count = dietary_prefs.get("meal_count", 3)
    target_meal_cals = target_cals / meal_count
    
    if 0.8 * target_meal_cals <= recommendation["calories"] <= 1.2 * target_meal_cals:
        reasons.append(f"At {recommendation['calories']} calories, this meal fits well within your daily calorie target.")
    
    # Check for dietary preferences match
    diet_type = dietary_prefs.get("diet_type", "Standard/No Restriction")
    if diet_type != "Standard/No Restriction":
        reasons.append(f"This meal is compatible with your {diet_type} diet preference.")
    
    # If no specific reasons found, add a general nutrition statement
    if not reasons:
        reasons.append("This balanced meal provides a good mix of nutrients to support your overall health goals.")
    
    return " ".join(reasons)
