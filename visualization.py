import plotly.express as px
import plotly.graph_objects as go
import pandas as pd

def create_nutrition_chart(food_item):
    """
    Create a visualization of the nutritional breakdown of a food item
    
    Parameters:
    -----------
    food_item : dict
        Dictionary containing nutritional information
        
    Returns:
    --------
    plotly.graph_objects.Figure
        A plotly figure object representing the nutritional breakdown
    """
    # Calculate macronutrient calories
    carb_calories = food_item["carbs"] * 4
    protein_calories = food_item["protein"] * 4
    fat_calories = food_item["fat"] * 9
    
    total_calories = carb_calories + protein_calories + fat_calories
    
    # Create data for pie chart
    labels = ["Carbs", "Protein", "Fat"]
    values = [carb_calories, protein_calories, fat_calories]
    percentages = [round((val / total_calories) * 100) for val in values]
    
    # Create custom hover text
    hover_text = [
        f"Carbs: {food_item['carbs']}g ({percentages[0]}%)",
        f"Protein: {food_item['protein']}g ({percentages[1]}%)",
        f"Fat: {food_item['fat']}g ({percentages[2]}%)"
    ]
    
    # Create pie chart
    fig = px.pie(
        values=values,
        names=labels,
        title="Calorie Sources",
        color=labels,
        color_discrete_map={
            "Carbs": "#3366CC",
            "Protein": "#109618",
            "Fat": "#FF9900"
        },
        hover_data=[percentages]
    )
    
    fig.update_traces(textposition='inside', textinfo='percent+label', hovertext=hover_text)
    
    fig.update_layout(
        legend=dict(orientation="h", yanchor="bottom", y=-0.1, xanchor="center", x=0.5),
        margin=dict(l=20, r=20, t=40, b=20),
        height=250
    )
    
    return fig

def create_macro_comparison_chart(actual_macros, target_macros):
    """
    Create a comparison bar chart between actual and target macronutrients
    
    Parameters:
    -----------
    actual_macros : dict
        Dictionary containing actual macronutrient values
    target_macros : dict
        Dictionary containing target macronutrient values
        
    Returns:
    --------
    plotly.graph_objects.Figure
        A plotly figure object representing the comparison
    """
    categories = ["Calories", "Carbs (g)", "Protein (g)", "Fat (g)"]
    
    actual_values = [
        actual_macros.get("calories", 0),
        actual_macros.get("carbs", 0),
        actual_macros.get("protein", 0),
        actual_macros.get("fat", 0)
    ]
    
    target_values = [
        target_macros.get("calories", 0),
        target_macros.get("carbs", 0),
        target_macros.get("protein", 0),
        target_macros.get("fat", 0)
    ]
    
    # Create dataframe for the chart
    df = pd.DataFrame({
        'Category': categories + categories,
        'Value': actual_values + target_values,
        'Type': ['Actual'] * len(categories) + ['Target'] * len(categories)
    })
    
    # Create grouped bar chart
    fig = px.bar(
        df,
        x='Category',
        y='Value',
        color='Type',
        barmode='group',
        color_discrete_map={
            'Actual': '#3366CC',
            'Target': '#FF9900'
        },
        title="Actual vs. Target Nutrition"
    )
    
    fig.update_layout(
        xaxis_title="",
        yaxis_title="Amount",
        legend=dict(orientation="h", yanchor="bottom", y=-0.2, xanchor="center", x=0.5),
        margin=dict(l=20, r=20, t=60, b=80)
    )
    
    return fig

def create_nutrient_radar_chart(food_items):
    """
    Create a radar chart comparing multiple food items across nutrient dimensions
    
    Parameters:
    -----------
    food_items : list of dict
        List of dictionaries containing food items with their nutritional values
        
    Returns:
    --------
    plotly.graph_objects.Figure
        A plotly figure object representing the radar comparison
    """
    # Define the nutrients to compare
    nutrients = ["calories", "protein", "carbs", "fat", "fiber", "sugar"]
    
    # Create the radar chart
    fig = go.Figure()
    
    for item in food_items:
        values = [item.get(nutrient, 0) for nutrient in nutrients]
        
        # Normalize calories to same scale as other nutrients
        if values[0] > 100:
            values[0] = values[0] / 10
            
        # Add trace for this food item
        fig.add_trace(go.Scatterpolar(
            r=values,
            theta=nutrients,
            fill='toself',
            name=item.get("name", "Food item")
        ))
    
    fig.update_layout(
        polar=dict(
            radialaxis=dict(
                visible=True,
                range=[0, max([max([item.get(nutrient, 0) for nutrient in nutrients[1:]]) for item in food_items]) * 1.2]
            )
        ),
        title="Nutrient Comparison",
        margin=dict(l=40, r=40, t=60, b=40)
    )
    
    return fig

def create_daily_nutrition_gauge(nutrient_value, target_value, nutrient_name):
    """
    Create a gauge chart showing progress toward daily nutrient target
    
    Parameters:
    -----------
    nutrient_value : float
        Current value of the nutrient
    target_value : float
        Target value for the nutrient
    nutrient_name : str
        Name of the nutrient
        
    Returns:
    --------
    plotly.graph_objects.Figure
        A plotly figure object representing the gauge
    """
    percentage = min(100, (nutrient_value / target_value) * 100) if target_value > 0 else 0
    
    # Determine color based on percentage
    if percentage < 50:
        color = "orange"
    elif percentage <= 100:
        color = "green"
    else:
        color = "red"
    
    # Create gauge chart
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=percentage,
        domain={'x': [0, 1], 'y': [0, 1]},
        title={'text': f"{nutrient_name}<br><span style='font-size:0.8em'>{nutrient_value} / {target_value}</span>"},
        gauge={
            'axis': {'range': [0, 100], 'tickwidth': 1, 'tickcolor': "darkblue"},
            'bar': {'color': color},
            'steps': [
                {'range': [0, 50], 'color': 'lightgray'},
                {'range': [50, 100], 'color': 'gray'}
            ],
            'threshold': {
                'line': {'color': "red", 'width': 4},
                'thickness': 0.75,
                'value': 100
            }
        }
    ))
    
    fig.update_layout(
        height=200,
        margin=dict(l=20, r=20, t=50, b=20)
    )
    
    return fig
