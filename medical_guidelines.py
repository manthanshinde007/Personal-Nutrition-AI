def get_disease_guidelines(disease_type):
    """
    Get dietary guidelines for managing specific chronic diseases
    
    Parameters:
    -----------
    disease_type : str
        Type of disease (e.g., 'diabetes', 'heart_disease')
        
    Returns:
    --------
    str
        Formatted guidelines for the specified disease
    """
    if disease_type == "diabetes":
        return """
### Diabetes Management Guidelines

**Carbohydrate Management**
- Monitor total carbohydrate intake (aim for 45-60% of total calories)
- Choose high fiber, low glycemic index carbohydrates
- Space carbohydrates evenly throughout the day
- Maintain consistent meal timing

**Healthy Food Choices**
- Non-starchy vegetables: Leafy greens, broccoli, peppers, etc. (at least half your plate)
- Lean proteins: Chicken, fish, tofu, legumes, eggs (about 1/4 of your plate)
- Healthy fats: Avocado, nuts, olive oil (in moderation)
- Whole grains: Brown rice, quinoa, whole wheat (about 1/4 of your plate)
- Fruits: Whole fruits over juices (in moderation)

**Foods to Limit**
- Refined carbohydrates: White bread, white rice, regular pasta
- Added sugars: Sodas, candy, desserts, sweetened drinks
- Processed foods high in sodium and unhealthy fats
- Excessive alcohol consumption

**Meal Timing**
- Aim for regular meals at consistent times daily
- Consider smaller, more frequent meals if it helps with blood sugar control
- Don't skip meals, especially if taking certain diabetes medications

**Monitoring**
- Track carbohydrate intake
- Monitor blood glucose levels as recommended by your healthcare provider
- Notice patterns between foods consumed and blood glucose responses
"""
    
    elif disease_type == "heart_disease":
        return """
### Heart Disease Management Guidelines

**Sodium Intake**
- Limit sodium to 1,500-2,300 mg per day
- Choose fresh foods over processed options
- Rinse canned foods to reduce sodium
- Use herbs and spices instead of salt for flavoring

**Fat Consumption**
- Limit saturated fats (fatty meats, full-fat dairy, coconut oil)
- Avoid trans fats completely (fried foods, some baked goods)
- Choose healthy fats: olive oil, avocados, nuts, fatty fish
- Limit total fat to 25-35% of daily calories

**Cholesterol Management**
- Limit dietary cholesterol to 200-300 mg per day
- Choose lean proteins: skinless poultry, fish, legumes
- Incorporate foods that actively lower cholesterol: oats, barley, nuts, fatty fish

**Heart-Healthy Choices**
- Fruits and vegetables: Aim for 4-5 servings each daily
- Whole grains: Brown rice, whole wheat bread, oats
- Lean proteins: Fish (especially fatty fish 2x weekly), skinless poultry, legumes
- Low-fat dairy products
- Foods rich in potassium, magnesium, and calcium

**Foods to Limit or Avoid**
- Processed meats: Bacon, sausage, deli meats
- Refined carbohydrates: White bread, pastries
- Sweetened beverages
- Excessive alcohol consumption

**Additional Considerations**
- Maintain a healthy weight
- Stay physically active
- Manage stress
- Consider the DASH or Mediterranean dietary patterns
- Be consistent with prescribed medications
"""
    
    else:
        return "Guidelines not available for the specified condition."

def get_nutrient_guidelines(health_conditions):
    """
    Get nutrient guidelines based on health conditions
    
    Parameters:
    -----------
    health_conditions : list
        List of health conditions
        
    Returns:
    --------
    dict
        Nutrient guidelines for the specified conditions
    """
    guidelines = {
        "calories": {
            "value": 2000,
            "description": "Base calorie needs"
        },
        "carbs": {
            "value": 250,  # 50% of calories from carbs (2000 * 0.5 / 4)
            "unit": "g",
            "description": "45-65% of total calories"
        },
        "protein": {
            "value": 100,  # 20% of calories from protein (2000 * 0.2 / 4)
            "unit": "g",
            "description": "15-20% of total calories"
        },
        "fat": {
            "value": 67,  # 30% of calories from fat (2000 * 0.3 / 9)
            "unit": "g",
            "description": "25-35% of total calories"
        },
        "saturated_fat": {
            "value": 22,  # 10% of calories from saturated fat (2000 * 0.1 / 9)
            "unit": "g",
            "description": "Limit to less than 10% of calories"
        },
        "trans_fat": {
            "value": 0,
            "unit": "g",
            "description": "Avoid completely"
        },
        "fiber": {
            "value": 28,
            "unit": "g",
            "description": "14g per 1000 calories consumed"
        },
        "sodium": {
            "value": 2300,
            "unit": "mg",
            "description": "Limit to 2300mg daily (general population)"
        },
        "sugar": {
            "value": 50,  # 10% of calories from added sugar (2000 * 0.1 / 4)
            "unit": "g",
            "description": "Limit added sugars to less than 10% of calories"
        }
    }
    
    # Adjust guidelines based on health conditions
    if "diabetes" in health_conditions:
        guidelines["carbs"]["value"] = 225  # 45% of calories from carbs (2000 * 0.45 / 4)
        guidelines["carbs"]["description"] = "45-50% of total calories for diabetes management"
        guidelines["fiber"]["value"] = 30
        guidelines["fiber"]["description"] = "Aim for higher fiber intake to help regulate blood sugar"
        guidelines["sugar"]["value"] = 25
        guidelines["sugar"]["description"] = "Limit added sugars to less than 5% of calories for diabetes"
    
    if "heart_disease" in health_conditions:
        guidelines["sodium"]["value"] = 1500
        guidelines["sodium"]["description"] = "Limit to 1500mg daily for heart disease"
        guidelines["saturated_fat"]["value"] = 13  # 6% of calories (2000 * 0.06 / 9)
        guidelines["saturated_fat"]["description"] = "Limit to less than 6% of calories for heart disease"
    
    if "hypertension" in health_conditions:
        guidelines["sodium"]["value"] = 1500
        guidelines["sodium"]["description"] = "Limit to 1500mg daily for hypertension"
    
    return guidelines
