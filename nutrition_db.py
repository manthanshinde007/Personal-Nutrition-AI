import random

def search_food(query, category="All", sort_option="Relevance", limit=10):
    """
    Search for food items in the nutrition database
    
    Parameters:
    -----------
    query : str
        Search query
    category : str
        Food category filter
    sort_option : str
        Option to sort results
    limit : int
        Maximum number of results to return
        
    Returns:
    --------
    list
        List of food items matching the search criteria
    """
    # In a real implementation, this would query an external food database API
    # For this demo, we're using a hardcoded database
    
    # Convert query to lowercase for case-insensitive matching
    query = query.lower()
    
    # Filter by search term and category
    results = []
    for item in get_food_database():
        # Check if search term matches name or description
        if query in item["name"].lower():
            # Filter by category if specified
            if category == "All" or item["category"] == category:
                results.append(item)
    
    # Sort results
    if sort_option == "Calories (Low to High)":
        results.sort(key=lambda x: x["calories"])
    elif sort_option == "Protein (High to Low)":
        results.sort(key=lambda x: x["protein"], reverse=True)
    elif sort_option == "Carbs (Low to High)":
        results.sort(key=lambda x: x["carbs"])
    
    # Limit the number of results
    return results[:limit]

def get_food_nutrition(food_id):
    """
    Get detailed nutrition information for a specific food item
    
    Parameters:
    -----------
    food_id : str
        Unique identifier for the food item
        
    Returns:
    --------
    dict
        Detailed nutrition information for the food item
    """
    # In a real implementation, this would query an external food database API
    # For this demo, we're using a hardcoded database
    
    for item in get_food_database():
        if item["id"] == food_id:
            return item
    
    return None

def get_food_database():
    """
    Get the database of food items with nutritional information
    
    Returns:
    --------
    list
        List of food items with nutritional information
    """
    # This would normally be retrieved from an external API or database
    # For this demo, we're using a hardcoded database
    return [
        {
            "id": "apple1",
            "name": "Apple",
            "category": "Fruits",
            "serving_size": "1 medium (182g)",
            "calories": 95,
            "protein": 0.5,
            "fat": 0.3,
            "carbs": 25,
            "fiber": 4.4,
            "sugar": 19,
            "sodium": 2,
            "cholesterol": 0,
            "health_benefits": [
                "Rich in antioxidants",
                "Contains soluble fiber that helps lower cholesterol",
                "Low glycemic index suitable for diabetes management"
            ],
            "health_considerations": []
        },
        {
            "id": "banana1",
            "name": "Banana",
            "category": "Fruits",
            "serving_size": "1 medium (118g)",
            "calories": 105,
            "protein": 1.3,
            "fat": 0.4,
            "carbs": 27,
            "fiber": 3.1,
            "sugar": 14,
            "sodium": 1,
            "cholesterol": 0,
            "health_benefits": [
                "Good source of potassium which helps regulate blood pressure",
                "Contains vitamin B6 for brain health",
                "Provides natural energy"
            ],
            "health_considerations": [
                "Higher in carbs than some other fruits"
            ]
        },
        {
            "id": "broccoli1",
            "name": "Broccoli",
            "category": "Vegetables",
            "serving_size": "1 cup chopped (91g)",
            "calories": 31,
            "protein": 2.5,
            "fat": 0.3,
            "carbs": 6,
            "fiber": 2.4,
            "sugar": 1.5,
            "sodium": 30,
            "cholesterol": 0,
            "health_benefits": [
                "High in vitamins C and K",
                "Contains cancer-fighting compounds",
                "Anti-inflammatory properties"
            ],
            "health_considerations": []
        },
        {
            "id": "salmon1",
            "name": "Salmon (Atlantic, cooked)",
            "category": "Protein Foods",
            "serving_size": "3 oz (85g)",
            "calories": 175,
            "protein": 19,
            "fat": 11,
            "carbs": 0,
            "fiber": 0,
            "sugar": 0,
            "sodium": 50,
            "cholesterol": 60,
            "health_benefits": [
                "Excellent source of omega-3 fatty acids for heart health",
                "High-quality protein",
                "Contains vitamin D and B vitamins"
            ],
            "health_considerations": [
                "Contains cholesterol",
                "May contain environmental contaminants"
            ]
        },
        {
            "id": "chicken1",
            "name": "Chicken Breast (skinless, cooked)",
            "category": "Protein Foods",
            "serving_size": "3 oz (85g)",
            "calories": 165,
            "protein": 31,
            "fat": 3.6,
            "carbs": 0,
            "fiber": 0,
            "sugar": 0,
            "sodium": 75,
            "cholesterol": 85,
            "health_benefits": [
                "Excellent source of lean protein",
                "Contains B vitamins",
                "Low in saturated fat"
            ],
            "health_considerations": [
                "Contains cholesterol"
            ]
        },
        {
            "id": "brownrice1",
            "name": "Brown Rice (cooked)",
            "category": "Grains",
            "serving_size": "1 cup (195g)",
            "calories": 215,
            "protein": 5,
            "fat": 1.8,
            "carbs": 45,
            "fiber": 3.5,
            "sugar": 0.7,
            "sodium": 10,
            "cholesterol": 0,
            "health_benefits": [
                "Whole grain with fiber",
                "Contains magnesium and selenium",
                "Low glycemic index compared to white rice"
            ],
            "health_considerations": [
                "Higher in calories and carbs"
            ]
        },
        {
            "id": "yogurt1",
            "name": "Greek Yogurt (plain, nonfat)",
            "category": "Dairy",
            "serving_size": "1 cup (245g)",
            "calories": 130,
            "protein": 23,
            "fat": 0.7,
            "carbs": 9,
            "fiber": 0,
            "sugar": 5,
            "sodium": 80,
            "cholesterol": 10,
            "health_benefits": [
                "High in protein",
                "Contains probiotics for gut health",
                "Good source of calcium"
            ],
            "health_considerations": [
                "Contains natural milk sugars",
                "Not suitable for vegans or those with dairy allergies"
            ]
        },
        {
            "id": "avocado1",
            "name": "Avocado",
            "category": "Fruits",
            "serving_size": "1/2 medium (68g)",
            "calories": 114,
            "protein": 1.3,
            "fat": 10.5,
            "carbs": 6,
            "fiber": 4.6,
            "sugar": 0.2,
            "sodium": 5,
            "cholesterol": 0,
            "health_benefits": [
                "Contains heart-healthy monounsaturated fats",
                "High in potassium",
                "Rich in fiber"
            ],
            "health_considerations": [
                "Higher in calories due to fat content"
            ]
        },
        {
            "id": "spinach1",
            "name": "Spinach (raw)",
            "category": "Vegetables",
            "serving_size": "3 cups (85g)",
            "calories": 20,
            "protein": 2.9,
            "fat": 0.4,
            "carbs": 3.6,
            "fiber": 2.2,
            "sugar": 0.4,
            "sodium": 65,
            "cholesterol": 0,
            "health_benefits": [
                "High in vitamins A, C, and K",
                "Contains iron and calcium",
                "Rich in antioxidants"
            ],
            "health_considerations": [
                "Contains oxalates which can affect calcium absorption"
            ]
        },
        {
            "id": "almonds1",
            "name": "Almonds",
            "category": "Protein Foods",
            "serving_size": "1 oz (28g)",
            "calories": 164,
            "protein": 6,
            "fat": 14,
            "carbs": 6,
            "fiber": 3.5,
            "sugar": 1.2,
            "sodium": 0,
            "cholesterol": 0,
            "health_benefits": [
                "Contains heart-healthy fats",
                "Good source of vitamin E and magnesium",
                "Provides protein and fiber"
            ],
            "health_considerations": [
                "Higher in calories",
                "May trigger allergies in some individuals"
            ]
        },
        {
            "id": "lentils1",
            "name": "Lentils (cooked)",
            "category": "Protein Foods",
            "serving_size": "1 cup (198g)",
            "calories": 230,
            "protein": 18,
            "fat": 0.8,
            "carbs": 40,
            "fiber": 15.6,
            "sugar": 3.6,
            "sodium": 4,
            "cholesterol": 0,
            "health_benefits": [
                "Excellent source of plant protein",
                "Very high in fiber",
                "Contains iron and folate",
                "Low glycemic index"
            ],
            "health_considerations": [
                "May cause digestive discomfort for some people"
            ]
        },
        {
            "id": "sweetpotato1",
            "name": "Sweet Potato (baked)",
            "category": "Vegetables",
            "serving_size": "1 medium (114g)",
            "calories": 103,
            "protein": 2.3,
            "fat": 0.2,
            "carbs": 24,
            "fiber": 3.8,
            "sugar": 7.4,
            "sodium": 41,
            "cholesterol": 0,
            "health_benefits": [
                "High in vitamin A and potassium",
                "Contains fiber",
                "Lower glycemic index than white potato"
            ],
            "health_considerations": [
                "Higher in natural sugars than some vegetables"
            ]
        },
        {
            "id": "quinoa1",
            "name": "Quinoa (cooked)",
            "category": "Grains",
            "serving_size": "1 cup (185g)",
            "calories": 222,
            "protein": 8.1,
            "fat": 3.6,
            "carbs": 39.4,
            "fiber": 5.2,
            "sugar": 1.6,
            "sodium": 13,
            "cholesterol": 0,
            "health_benefits": [
                "Complete protein with all essential amino acids",
                "Good source of fiber and minerals",
                "Gluten-free grain alternative"
            ],
            "health_considerations": [
                "Higher in calories than some other grains"
            ]
        },
        {
            "id": "egg1",
            "name": "Egg (whole, large)",
            "category": "Protein Foods",
            "serving_size": "1 large (50g)",
            "calories": 72,
            "protein": 6.3,
            "fat": 4.8,
            "carbs": 0.4,
            "fiber": 0,
            "sugar": 0.4,
            "sodium": 71,
            "cholesterol": 186,
            "health_benefits": [
                "High-quality protein",
                "Contains choline for brain health",
                "Source of vitamin D and B vitamins"
            ],
            "health_considerations": [
                "High in cholesterol (though dietary cholesterol has less impact than once thought)"
            ]
        },
        {
            "id": "oatmeal1",
            "name": "Oatmeal (cooked)",
            "category": "Grains",
            "serving_size": "1 cup (234g)",
            "calories": 158,
            "protein": 6.1,
            "fat": 3.2,
            "carbs": 27,
            "fiber": 4,
            "sugar": 1.1,
            "sodium": 115,
            "cholesterol": 0,
            "health_benefits": [
                "Contains beta-glucan fiber that can lower cholesterol",
                "Provides sustainable energy",
                "Low glycemic index when prepared without sugar"
            ],
            "health_considerations": [
                "Contains gluten in trace amounts (though certified gluten-free options are available)"
            ]
        },
        {
            "id": "tomato1",
            "name": "Tomato",
            "category": "Vegetables",
            "serving_size": "1 medium (123g)",
            "calories": 22,
            "protein": 1.1,
            "fat": 0.2,
            "carbs": 4.8,
            "fiber": 1.5,
            "sugar": 3.2,
            "sodium": 6,
            "cholesterol": 0,
            "health_benefits": [
                "Contains lycopene, an antioxidant linked to heart health",
                "Source of vitamins A and C",
                "Low in calories"
            ],
            "health_considerations": [
                "Nightshade vegetable that may trigger inflammation in some individuals"
            ]
        }
    ]
