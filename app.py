import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime

from data_handler import (initialize_session_state, save_user_profile,
                          save_health_data, save_dietary_preferences)
from recommendation_engine import generate_recommendations
from visualization import create_nutrition_chart
from nutrition_db import search_food
from medical_guidelines import get_disease_guidelines
from utils import calculate_bmi, calculate_calorie_needs

# App setup
st.set_page_config(page_title="NutriGuide - AI Dietary Recommendations",
                   page_icon="🥗",
                   layout="wide")

# Initialize session state
initialize_session_state()

# App title and description
st.title("🥗 NutriGuide")
st.subheader(
    "AI-Powered Dietary Recommendations for Chronic Disease Management")

# Sidebar navigation
page = st.sidebar.radio("Navigation", [
    "Profile Setup", "Health Data", "Dietary Preferences", "Recommendations",
    "Food Search", "Reports"
])

# Profile Setup Page
if page == "Profile Setup":
    st.header("Profile Setup")

    with st.form("profile_form"):
        col1, col2 = st.columns(2)
        with col1:
            name = st.text_input("Full Name",
                                 st.session_state.profile.get("name", ""))
            age = st.number_input("Age", 18, 120,
                                  st.session_state.profile.get("age", 30))
            gender = st.selectbox(
                "Gender", ["Male", "Female", "Other"],
                index=["Male", "Female", "Other"
                       ].index(st.session_state.profile.get("gender", "Male")))

        with col2:
            email = st.text_input("Email",
                                  st.session_state.profile.get("email", ""))
            height = st.number_input(
                "Height (cm)", 100, 250,
                st.session_state.profile.get("height", 170))
            weight = st.number_input(
                "Weight (kg)", 30, 300,
                st.session_state.profile.get("weight", 70))

        submit_button = st.form_submit_button("Save Profile")

        if submit_button:
            profile_data = {
                "name": name,
                "age": age,
                "gender": gender,
                "email": email,
                "height": height,
                "weight": weight,
                "bmi": calculate_bmi(height, weight),
                "updated_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
            save_user_profile(profile_data)
            st.success("Profile saved successfully!")

    # Display BMI if profile exists
    if st.session_state.profile:
        st.subheader("Current BMI")
        bmi = st.session_state.profile.get("bmi", 0)

        col1, col2 = st.columns([1, 2])
        with col1:
            st.metric("BMI", f"{bmi:.1f}")

        with col2:
            if bmi < 18.5:
                st.warning("Underweight - BMI less than 18.5")
            elif 18.5 <= bmi < 25:
                st.success("Normal weight - BMI between 18.5 and 24.9")
            elif 25 <= bmi < 30:
                st.warning("Overweight - BMI between 25 and 29.9")
            else:
                st.error("Obesity - BMI of 30 or greater")

# Health Data Page
elif page == "Health Data":
    st.header("Health Data")

    if not st.session_state.profile:
        st.warning("Please complete your profile first!")
    else:
        with st.form("health_data_form"):
            col1, col2 = st.columns(2)

            with col1:
                has_diabetes = st.checkbox(
                    "Diagnosed with Diabetes",
                    value=st.session_state.health_data.get(
                        "has_diabetes", False))
                diabetes_type = st.selectbox(
                    "Diabetes Type", [
                        "Type 1", "Type 2", "Gestational", "Pre-diabetes",
                        "None"
                    ],
                    index=[
                        "Type 1", "Type 2", "Gestational", "Pre-diabetes",
                        "None"
                    ].index(
                        st.session_state.health_data.get(
                            "diabetes_type", "None")))
                blood_glucose = st.number_input(
                    "Fasting Blood Glucose (mg/dL)", 50, 500,
                    st.session_state.health_data.get("blood_glucose", 95))

            with col2:
                has_heart_disease = st.checkbox(
                    "Diagnosed with Heart Disease",
                    value=st.session_state.health_data.get(
                        "has_heart_disease", False))
                heart_condition = st.selectbox(
                    "Heart Condition", [
                        "Hypertension", "Coronary Artery Disease",
                        "Heart Failure", "Arrhythmia", "None"
                    ],
                    index=[
                        "Hypertension", "Coronary Artery Disease",
                        "Heart Failure", "Arrhythmia", "None"
                    ].index(
                        st.session_state.health_data.get(
                            "heart_condition", "None")))
                blood_pressure = st.text_input(
                    "Blood Pressure (systolic/diastolic)",
                    st.session_state.health_data.get("blood_pressure",
                                                     "120/80"))

            activity_level = st.select_slider(
                "Activity Level",
                options=[
                    "Sedentary", "Lightly Active", "Moderately Active",
                    "Very Active", "Extremely Active"
                ],
                value=st.session_state.health_data.get("activity_level",
                                                       "Moderately Active"))

            other_conditions = st.text_area(
                "Other Health Conditions or Allergies",
                st.session_state.health_data.get("other_conditions", ""))

            medications = st.text_area(
                "Current Medications",
                st.session_state.health_data.get("medications", ""))

            submit_button = st.form_submit_button("Save Health Data")

            if submit_button:
                health_data = {
                    "has_diabetes": has_diabetes,
                    "diabetes_type": diabetes_type if has_diabetes else "None",
                    "blood_glucose": blood_glucose,
                    "has_heart_disease": has_heart_disease,
                    "heart_condition":
                    heart_condition if has_heart_disease else "None",
                    "blood_pressure": blood_pressure,
                    "activity_level": activity_level,
                    "other_conditions": other_conditions,
                    "medications": medications,
                    "updated_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                }
                save_health_data(health_data)
                st.success("Health data saved successfully!")

        # Display guidelines based on health condition
        if st.session_state.health_data:
            st.subheader("Medical Guidelines")

            if st.session_state.health_data.get("has_diabetes", False):
                with st.expander("Diabetes Management Guidelines",
                                 expanded=True):
                    guidelines = get_disease_guidelines("diabetes")
                    st.write(guidelines)

            if st.session_state.health_data.get("has_heart_disease", False):
                with st.expander("Heart Disease Management Guidelines",
                                 expanded=True):
                    guidelines = get_disease_guidelines("heart_disease")
                    st.write(guidelines)

# Dietary Preferences Page
elif page == "Dietary Preferences":
    st.header("Dietary Preferences")

    if not st.session_state.profile:
        st.warning("Please complete your profile first!")
    else:
        with st.form("dietary_preferences_form"):
            diet_type = st.selectbox("Diet Type", [
                "Standard/No Restriction", "Vegetarian", "Vegan",
                "Pescatarian", "Keto", "Paleo", "Mediterranean", "DASH",
                "Gluten-Free"
            ],
                                     index=[
                                         "Standard/No Restriction",
                                         "Vegetarian", "Vegan", "Pescatarian",
                                         "Keto", "Paleo", "Mediterranean",
                                         "DASH", "Gluten-Free"
                                     ].index(
                                         st.session_state.dietary_prefs.get(
                                             "diet_type",
                                             "Standard/No Restriction")))

            meal_count = st.slider(
                "Number of Meals per Day", 2, 6,
                st.session_state.dietary_prefs.get("meal_count", 3))

            st.subheader("Food Preferences")
            col1, col2 = st.columns(2)

            with col1:
                st.write("Foods You Like")
                preferred_foods = st.text_area(
                    "Enter foods you enjoy (comma separated)",
                    st.session_state.dietary_prefs.get("preferred_foods", ""))

                carb_preference = st.select_slider(
                    "Carbohydrate Preference",
                    options=["Low", "Moderate", "High"],
                    value=st.session_state.dietary_prefs.get(
                        "carb_preference", "Moderate"))

            with col2:
                st.write("Foods to Avoid")
                avoided_foods = st.text_area(
                    "Enter foods you dislike or are allergic to (comma separated)",
                    st.session_state.dietary_prefs.get("avoided_foods", ""))

                protein_preference = st.select_slider(
                    "Protein Preference",
                    options=["Low", "Moderate", "High"],
                    value=st.session_state.dietary_prefs.get(
                        "protein_preference", "Moderate"))

            st.subheader("Nutritional Goals")
            calorie_target = st.number_input(
                "Daily Calorie Target (kcal)", 1000, 4000,
                st.session_state.dietary_prefs.get("calorie_target", 2000))

            sodium_restriction = st.checkbox(
                "Sodium Restriction",
                st.session_state.dietary_prefs.get("sodium_restriction",
                                                   False))

            sugar_restriction = st.checkbox(
                "Sugar Restriction",
                st.session_state.dietary_prefs.get("sugar_restriction", False))

            additional_notes = st.text_area(
                "Additional Notes or Preferences",
                st.session_state.dietary_prefs.get("additional_notes", ""))

            submit_button = st.form_submit_button("Save Dietary Preferences")

            if submit_button:
                dietary_prefs = {
                    "diet_type": diet_type,
                    "meal_count": meal_count,
                    "preferred_foods": preferred_foods,
                    "avoided_foods": avoided_foods,
                    "carb_preference": carb_preference,
                    "protein_preference": protein_preference,
                    "calorie_target": calorie_target,
                    "sodium_restriction": sodium_restriction,
                    "sugar_restriction": sugar_restriction,
                    "additional_notes": additional_notes,
                    "updated_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                }
                save_dietary_preferences(dietary_prefs)
                st.success("Dietary preferences saved successfully!")

        # Display estimated calorie needs if profile and health data exist
        if st.session_state.profile and st.session_state.health_data:
            st.subheader("Estimated Calorie Needs")

            age = st.session_state.profile.get("age", 30)
            gender = st.session_state.profile.get("gender", "Male")
            weight = st.session_state.profile.get("weight", 70)
            height = st.session_state.profile.get("height", 170)
            activity = st.session_state.health_data.get(
                "activity_level", "Moderately Active")

            estimated_calories = calculate_calorie_needs(
                age, gender, weight, height, activity)

            st.metric("Daily Calorie Needs", f"{estimated_calories} kcal")
            st.info(
                "This is an estimate based on your profile and activity level. Adjust as needed based on your health conditions and goals."
            )

# Recommendations Page
elif page == "Recommendations":
    st.header("Your Personalized Recommendations")

    if not (st.session_state.profile and st.session_state.health_data
            and st.session_state.dietary_prefs):
        st.warning(
            "Please complete your profile, health data, and dietary preferences first!"
        )
    else:
        # Recommendation filters
        col1, col2, col3 = st.columns(3)
        with col1:
            meal_type = st.selectbox(
                "Meal Type", ["Breakfast", "Lunch", "Dinner", "Snack", "All"])
        with col2:
            sort_by = st.selectbox("Sort By", [
                "Relevance", "Calories (Low to High)", "Calories (High to Low)"
            ])
        with col3:
            if st.button("Generate Recommendations"):
                st.session_state.recommendations = generate_recommendations(
                    st.session_state.profile, st.session_state.health_data,
                    st.session_state.dietary_prefs)

        # Display recommendations if available
        if "recommendations" in st.session_state and st.session_state.recommendations:
            recommendations = st.session_state.recommendations

            # Filter by meal type if needed
            if meal_type != "All":
                recommendations = [
                    r for r in recommendations if r["meal_type"] == meal_type
                ]

            # Sort recommendations
            if sort_by == "Calories (Low to High)":
                recommendations = sorted(recommendations,
                                         key=lambda x: x["calories"])
            elif sort_by == "Calories (High to Low)":
                recommendations = sorted(recommendations,
                                         key=lambda x: x["calories"],
                                         reverse=True)

            # Display recommendations
            if not recommendations:
                st.info(
                    f"No {meal_type.lower()} recommendations available. Try a different meal type or update your preferences."
                )
            else:
                st.write(f"Showing {len(recommendations)} recommendation(s)")

                for i, rec in enumerate(recommendations):
                    with st.expander(f"{rec['meal_type']}: {rec['name']}",
                                     expanded=i == 0):
                        col1, col2 = st.columns([3, 2])

                        with col1:
                            st.subheader(rec["name"])
                            st.write(rec["description"])

                            st.markdown("**Ingredients:**")
                            for ing in rec["ingredients"]:
                                st.write(f"- {ing}")

                            st.markdown("**Instructions:**")
                            for j, step in enumerate(rec["instructions"], 1):
                                st.write(f"{j}. {step}")

                            st.markdown(
                                "**Why this recommendation works for you:**")
                            st.write(rec["recommendation_reason"])

                        with col2:
                            # Nutrition info
                            st.markdown("**Nutrition Information:**")

                            metrics_col1, metrics_col2 = st.columns(2)
                            with metrics_col1:
                                st.metric("Calories",
                                          f"{rec['calories']} kcal")
                                st.metric("Protein", f"{rec['protein']}g")
                                st.metric("Fat", f"{rec['fat']}g")
                            with metrics_col2:
                                st.metric("Carbs", f"{rec['carbs']}g")
                                st.metric("Fiber", f"{rec['fiber']}g")
                                st.metric("Sugar", f"{rec['sugar']}g")

                            # Nutrition visualization
                            fig = create_nutrition_chart(rec)
                            st.plotly_chart(fig, use_container_width=True)

                            # Health tags
                            st.markdown("**Health Tags:**")
                            tags_col1, tags_col2 = st.columns(2)
                            for j, tag in enumerate(rec["health_tags"]):
                                if j % 2 == 0:
                                    tags_col1.markdown(f"✓ {tag}")
                                else:
                                    tags_col2.markdown(f"✓ {tag}")

# Food Search Page
elif page == "Food Search":
    st.header("Food Search & Nutrition Information")

    # Search interface
    search_query = st.text_input("Search for a food item", "")
    col1, col2, col3 = st.columns(3)
    with col1:
        category = st.selectbox("Category Filter", [
            "All", "Fruits", "Vegetables", "Grains", "Protein Foods", "Dairy",
            "Beverages", "Mixed Dishes"
        ])
    with col2:
        sort_option = st.selectbox("Sort Results By", [
            "Relevance", "Calories (Low to High)", "Protein (High to Low)",
            "Carbs (Low to High)"
        ])
    with col3:
        show_count = st.slider("Results to show", 5, 25, 10)

    # Perform search on button click
    if st.button("Search"):
        with st.spinner("Searching food database..."):
            search_results = search_food(search_query, category, sort_option,
                                         show_count)

            if not search_results:
                st.info(
                    "No results found. Try another search term or category.")
            else:
                st.success(f"Found {len(search_results)} results")

                # Display search results
                for i, item in enumerate(search_results):
                    with st.expander(f"{item['name']} ({item['category']})",
                                     expanded=i == 0):
                        col1, col2 = st.columns([1, 1])

                        with col1:
                            st.subheader(item["name"])
                            st.write(f"Category: {item['category']}")
                            st.write(f"Serving size: {item['serving_size']}")

                            # Display nutrition information
                            st.markdown("**Nutrition per serving:**")
                            nutrition_cols = st.columns(2)
                            with nutrition_cols[0]:
                                st.metric("Calories",
                                          f"{item['calories']} kcal")
                                st.metric("Protein", f"{item['protein']}g")
                                st.metric("Fat", f"{item['fat']}g")
                                st.metric("Carbs", f"{item['carbs']}g")
                            with nutrition_cols[1]:
                                st.metric("Fiber", f"{item['fiber']}g")
                                st.metric("Sugar", f"{item['sugar']}g")
                                st.metric("Sodium", f"{item['sodium']}mg")
                                st.metric("Cholesterol",
                                          f"{item['cholesterol']}mg")

                        with col2:
                            # Nutrition visualization
                            st.markdown("**Nutrient Breakdown:**")
                            fig = px.pie(names=["Carbs", "Protein", "Fat"],
                                         values=[
                                             item["carbs"] * 4,
                                             item["protein"] * 4,
                                             item["fat"] * 9
                                         ],
                                         title="Calorie Sources")
                            st.plotly_chart(fig, use_container_width=True)

                            # Health information
                            st.markdown("**Health Information:**")
                            if item.get("health_benefits"):
                                st.markdown("**Benefits:**")
                                for benefit in item["health_benefits"]:
                                    st.write(f"✓ {benefit}")

                            if item.get("health_considerations"):
                                st.markdown("**Considerations:**")
                                for consideration in item[
                                        "health_considerations"]:
                                    st.write(f"⚠ {consideration}")

# Reports Page
elif page == "Reports":
    st.header("Nutrition Reports & Analysis")

    if not (st.session_state.profile and st.session_state.health_data
            and st.session_state.dietary_prefs):
        st.warning(
            "Please complete your profile, health data, and dietary preferences first!"
        )
    else:
        # Tabs for different reports
        tab1, tab2, tab3 = st.tabs([
            "Nutritional Summary", "Health Risk Analysis",
            "Improvement Suggestions"
        ])

        with tab1:
            st.subheader("Nutritional Summary")

            # Check if recommendations exist
            if "recommendations" not in st.session_state or not st.session_state.recommendations:
                st.info(
                    "Generate recommendations first to see your nutritional summary."
                )
            else:
                # Calculate average nutritional values from recommendations
                total_cals = sum(r["calories"]
                                 for r in st.session_state.recommendations)
                total_protein = sum(r["protein"]
                                    for r in st.session_state.recommendations)
                total_carbs = sum(r["carbs"]
                                  for r in st.session_state.recommendations)
                total_fat = sum(r["fat"]
                                for r in st.session_state.recommendations)
                total_fiber = sum(r["fiber"]
                                  for r in st.session_state.recommendations)
                total_sugar = sum(r["sugar"]
                                  for r in st.session_state.recommendations)

                avg_cals = total_cals / len(st.session_state.recommendations)
                avg_protein = total_protein / len(
                    st.session_state.recommendations)
                avg_carbs = total_carbs / len(st.session_state.recommendations)
                avg_fat = total_fat / len(st.session_state.recommendations)
                avg_fiber = total_fiber / len(st.session_state.recommendations)
                avg_sugar = total_sugar / len(st.session_state.recommendations)

                # Display summary
                st.markdown("**Average Nutrition Per Meal:**")
                col1, col2, col3 = st.columns(3)

                with col1:
                    st.metric("Calories", f"{avg_cals:.1f} kcal")
                    st.metric("Protein", f"{avg_protein:.1f}g")

                with col2:
                    st.metric("Carbs", f"{avg_carbs:.1f}g")
                    st.metric("Fat", f"{avg_fat:.1f}g")

                with col3:
                    st.metric("Fiber", f"{avg_fiber:.1f}g")
                    st.metric("Sugar", f"{avg_sugar:.1f}g")

                # Calculate daily totals based on meal count
                meal_count = st.session_state.dietary_prefs.get(
                    "meal_count", 3)

                st.markdown(
                    f"**Estimated Daily Totals (based on {meal_count} meals):**"
                )
                col1, col2, col3 = st.columns(3)

                with col1:
                    st.metric("Daily Calories",
                              f"{avg_cals * meal_count:.1f} kcal")
                    st.metric("Daily Protein",
                              f"{avg_protein * meal_count:.1f}g")

                with col2:
                    st.metric("Daily Carbs", f"{avg_carbs * meal_count:.1f}g")
                    st.metric("Daily Fat", f"{avg_fat * meal_count:.1f}g")

                with col3:
                    st.metric("Daily Fiber", f"{avg_fiber * meal_count:.1f}g")
                    st.metric("Daily Sugar", f"{avg_sugar * meal_count:.1f}g")

                # Create macronutrient distribution chart
                st.subheader("Macronutrient Distribution")

                macros_data = {
                    "Nutrient": ["Carbs", "Protein", "Fat"],
                    "Calories": [
                        avg_carbs * 4 * meal_count,
                        avg_protein * 4 * meal_count, avg_fat * 9 * meal_count
                    ]
                }
                macros_df = pd.DataFrame(macros_data)
                macros_df["Percentage"] = (macros_df["Calories"] /
                                           macros_df["Calories"].sum()) * 100

                fig = px.pie(macros_df,
                             names="Nutrient",
                             values="Calories",
                             title="Daily Calorie Sources",
                             hole=0.4,
                             color="Nutrient",
                             color_discrete_map={
                                 "Carbs": "#3366CC",
                                 "Protein": "#109618",
                                 "Fat": "#FF9900"
                             })
                fig.update_traces(textposition='inside',
                                  textinfo='percent+label')
                st.plotly_chart(fig, use_container_width=True)

                # Display target recommendations and actual values
                st.subheader("Nutritional Targets vs. Recommendations")

                # Create comparison dataframe
                target_cals = st.session_state.dietary_prefs.get(
                    "calorie_target", 2000)

                if st.session_state.health_data.get("has_diabetes", False):
                    target_carbs_pct = 0.45  # 45% for diabetes
                else:
                    target_carbs_pct = 0.55  # 55% for heart disease/general

                target_protein_pct = 0.20  # 20% protein
                target_fat_pct = 1 - target_carbs_pct - target_protein_pct  # Remaining for fat

                target_carbs_cals = target_cals * target_carbs_pct
                target_protein_cals = target_cals * target_protein_pct
                target_fat_cals = target_cals * target_fat_pct

                target_carbs_g = target_carbs_cals / 4
                target_protein_g = target_protein_cals / 4
                target_fat_g = target_fat_cals / 9

                # Calculate actual values from recommendations
                actual_cals = avg_cals * meal_count
                actual_carbs_g = avg_carbs * meal_count
                actual_protein_g = avg_protein * meal_count
                actual_fat_g = avg_fat * meal_count

                # Create comparison dataframe
                comparison_data = {
                    "Nutrient": ["Calories", "Carbs", "Protein", "Fat"],
                    "Target": [
                        target_cals, target_carbs_g, target_protein_g,
                        target_fat_g
                    ],
                    "Actual": [
                        actual_cals, actual_carbs_g, actual_protein_g,
                        actual_fat_g
                    ]
                }
                comparison_df = pd.DataFrame(comparison_data)
                comparison_df["Difference"] = comparison_df[
                    "Actual"] - comparison_df["Target"]
                comparison_df["Percentage"] = (comparison_df["Actual"] /
                                               comparison_df["Target"]) * 100

                # Display comparison chart
                fig = px.bar(comparison_df,
                             x="Nutrient",
                             y=["Target", "Actual"],
                             barmode="group",
                             title="Daily Targets vs. Recommendations",
                             labels={
                                 "value": "Amount",
                                 "variable": ""
                             })
                st.plotly_chart(fig, use_container_width=True)

                # Display percentage difference
                st.markdown("**Percent of Target:**")
                col1, col2, col3, col4 = st.columns(4)

                with col1:
                    pct = comparison_df.loc[comparison_df["Nutrient"] ==
                                            "Calories", "Percentage"].values[0]
                    st.metric("Calories", f"{pct:.1f}%", f"{pct - 100:.1f}%")

                with col2:
                    pct = comparison_df.loc[comparison_df["Nutrient"] ==
                                            "Carbs", "Percentage"].values[0]
                    st.metric("Carbs", f"{pct:.1f}%", f"{pct - 100:.1f}%")

                with col3:
                    pct = comparison_df.loc[comparison_df["Nutrient"] ==
                                            "Protein", "Percentage"].values[0]
                    st.metric("Protein", f"{pct:.1f}%", f"{pct - 100:.1f}%")

                with col4:
                    pct = comparison_df.loc[comparison_df["Nutrient"] == "Fat",
                                            "Percentage"].values[0]
                    st.metric("Fat", f"{pct:.1f}%", f"{pct - 100:.1f}%")

        with tab2:
            st.subheader("Health Risk Analysis")

            # Display health risks based on profile and health data
            bmi = st.session_state.profile.get("bmi", 0)
            has_diabetes = st.session_state.health_data.get(
                "has_diabetes", False)
            has_heart_disease = st.session_state.health_data.get(
                "has_heart_disease", False)

            risk_score = 0
            risk_factors = []

            # BMI risk assessment
            if bmi < 18.5:
                risk_score += 1
                risk_factors.append("BMI below healthy range (underweight)")
            elif 25 <= bmi < 30:
                risk_score += 2
                risk_factors.append("BMI above healthy range (overweight)")
            elif bmi >= 30:
                risk_score += 3
                risk_factors.append("BMI indicates obesity")

            # Disease risk assessment
            if has_diabetes:
                diabetes_type = st.session_state.health_data.get(
                    "diabetes_type", "None")
                if diabetes_type == "Type 1":
                    risk_score += 2
                    risk_factors.append("Type 1 Diabetes")
                elif diabetes_type == "Type 2":
                    risk_score += 3
                    risk_factors.append("Type 2 Diabetes")
                else:
                    risk_score += 1
                    risk_factors.append(f"{diabetes_type}")

            if has_heart_disease:
                heart_condition = st.session_state.health_data.get(
                    "heart_condition", "None")
                risk_score += 3
                risk_factors.append(f"Heart Disease: {heart_condition}")

            # Blood pressure assessment
            bp_str = st.session_state.health_data.get("blood_pressure",
                                                      "120/80")
            try:
                systolic, diastolic = map(int, bp_str.split("/"))
                if systolic >= 140 or diastolic >= 90:
                    risk_score += 2
                    risk_factors.append(f"High blood pressure ({bp_str})")
                elif systolic >= 130 or diastolic >= 85:
                    risk_score += 1
                    risk_factors.append(f"Elevated blood pressure ({bp_str})")
            except:
                pass

            # Dietary risk assessment
            dietary_prefs = st.session_state.dietary_prefs
            if dietary_prefs:
                if dietary_prefs.get("carb_preference",
                                     "Moderate") == "High" and has_diabetes:
                    risk_score += 2
                    risk_factors.append(
                        "High carbohydrate preference with diabetes")

                if not dietary_prefs.get("sodium_restriction",
                                         False) and has_heart_disease:
                    risk_score += 2
                    risk_factors.append(
                        "No sodium restriction with heart disease")

            # Calculate overall risk level
            if risk_score <= 2:
                risk_level = "Low"
                risk_color = "green"
            elif risk_score <= 5:
                risk_level = "Moderate"
                risk_color = "yellow"
            elif risk_score <= 8:
                risk_level = "High"
                risk_color = "orange"
            else:
                risk_level = "Very High"
                risk_color = "red"

            # Display risk assessment
            col1, col2 = st.columns([1, 3])

            with col1:
                st.markdown(
                    f"### Risk Level: <span style='color:{risk_color}'>{risk_level}</span>",
                    unsafe_allow_html=True)

                # Create gauge chart for risk score
                max_score = 12
                fig = px.pie(values=[risk_score, max_score - risk_score],
                             names=["Risk Score", ""],
                             hole=0.7,
                             color_discrete_sequence=[risk_color, "#EAEAEA"])
                fig.update_layout(annotations=[
                    dict(text=f"{risk_score}/{max_score}",
                         x=0.5,
                         y=0.5,
                         font_size=20,
                         showarrow=False)
                ])
                fig.update_traces(showlegend=False)
                st.plotly_chart(fig)

            with col2:
                if risk_factors:
                    st.markdown("**Risk Factors Identified:**")
                    for factor in risk_factors:
                        st.markdown(f"⚠️ {factor}")
                else:
                    st.success("No significant risk factors identified.")

                # Display specific recommendations based on conditions
                st.markdown("**Condition-Specific Considerations:**")

                if has_diabetes:
                    st.markdown("""
                    **Diabetes Management:**
                    - Monitor carbohydrate intake
                    - Choose foods with low glycemic index
                    - Regular meal timing is important
                    - Include fiber-rich foods
                    """)

                if has_heart_disease:
                    st.markdown("""
                    **Heart Disease Management:**
                    - Limit sodium intake to <2,300mg daily
                    - Focus on healthy fats (omega-3, monounsaturated)
                    - Limit saturated and trans fats
                    - Include foods rich in potassium, magnesium, and fiber
                    """)

                if bmi >= 25:
                    st.markdown("""
                    **Weight Management:**
                    - Create a moderate calorie deficit
                    - Focus on nutrient-dense, low-calorie foods
                    - Increase physical activity
                    - Monitor portion sizes
                    """)

        with tab3:
            st.subheader("Personalized Improvement Suggestions")

            # Generate suggestions based on user data
            suggestions = []

            # Check if recommendations exist
            if "recommendations" in st.session_state and st.session_state.recommendations:
                # Calculate daily nutrition from recommendations
                meal_count = st.session_state.dietary_prefs.get(
                    "meal_count", 3)
                daily_cals = sum(
                    r["calories"]
                    for r in st.session_state.recommendations) / len(
                        st.session_state.recommendations) * meal_count
                daily_protein = sum(
                    r["protein"]
                    for r in st.session_state.recommendations) / len(
                        st.session_state.recommendations) * meal_count
                daily_carbs = sum(
                    r["carbs"]
                    for r in st.session_state.recommendations) / len(
                        st.session_state.recommendations) * meal_count
                daily_fat = sum(
                    r["fat"] for r in st.session_state.recommendations) / len(
                        st.session_state.recommendations) * meal_count
                daily_fiber = sum(
                    r["fiber"]
                    for r in st.session_state.recommendations) / len(
                        st.session_state.recommendations) * meal_count
                daily_sugar = sum(
                    r["sugar"]
                    for r in st.session_state.recommendations) / len(
                        st.session_state.recommendations) * meal_count

                # Get target calories
                target_cals = st.session_state.dietary_prefs.get(
                    "calorie_target", 2000)

                # Check if calories are too high
                if daily_cals > target_cals * 1.1:  # 10% over target
                    suggestions.append({
                        "category": "Calories",
                        "suggestion":
                        "Your dietary plan provides more calories than your target. Consider reducing portion sizes or choosing lower-calorie alternatives.",
                        "importance": "High"
                    })

                # Check if calories are too low
                elif daily_cals < target_cals * 0.9:  # 10% under target
                    suggestions.append({
                        "category": "Calories",
                        "suggestion":
                        "Your dietary plan provides fewer calories than your target. Consider increasing portion sizes or adding nutrient-dense foods.",
                        "importance": "High"
                    })

                # Check protein intake
                weight_kg = st.session_state.profile.get("weight", 70)
                min_protein = weight_kg * 0.8  # 0.8g per kg minimum

                if has_diabetes or has_heart_disease:
                    min_protein = weight_kg * 1.0  # Higher protein for chronic conditions

                if daily_protein < min_protein:
                    suggestions.append({
                        "category": "Protein",
                        "suggestion":
                        f"Your protein intake is lower than recommended for your weight. Aim for at least {min_protein:.0f}g of protein daily.",
                        "importance": "High"
                    })

                # Check fiber intake
                min_fiber = 25  # Minimum fiber recommendation

                if daily_fiber < min_fiber:
                    suggestions.append({
                        "category": "Fiber",
                        "suggestion":
                        f"Your fiber intake is lower than recommended. Aim for at least {min_fiber}g of fiber daily by including more whole grains, legumes, fruits, and vegetables.",
                        "importance": "Medium"
                    })

                # Diabetes-specific suggestions
                if has_diabetes:
                    # Check carb proportion
                    carb_cals = daily_carbs * 4
                    carb_percent = (carb_cals / daily_cals) * 100

                    if carb_percent > 50:
                        suggestions.append({
                            "category": "Carbohydrates",
                            "suggestion":
                            "Your carbohydrate intake is higher than recommended for diabetes management. Consider reducing carbs to 45-50% of your total calories.",
                            "importance": "High"
                        })

                    # Check sugar intake
                    if daily_sugar > 25:  # General recommendation for added sugars
                        suggestions.append({
                            "category": "Sugar",
                            "suggestion":
                            "Your sugar intake is higher than recommended for diabetes management. Try to reduce added sugars and choose foods with a lower glycemic index.",
                            "importance": "High"
                        })

                # Heart disease-specific suggestions
                if has_heart_disease:
                    # Check fat composition (we don't have detailed fat breakdown, so this is general)
                    fat_cals = daily_fat * 9
                    fat_percent = (fat_cals / daily_cals) * 100

                    if fat_percent > 30:
                        suggestions.append({
                            "category": "Fat",
                            "suggestion":
                            "Your fat intake is higher than recommended for heart disease management. Aim to keep total fat intake to 25-30% of calories and focus on healthy fats.",
                            "importance": "High"
                        })

                    # Sodium suggestion
                    suggestions.append({
                        "category": "Sodium",
                        "suggestion":
                        "For heart disease management, limit sodium intake to 1,500-2,300mg per day. Choose fresh foods over processed options and use herbs and spices instead of salt.",
                        "importance": "High"
                    })

            # General suggestions based on profile and health data

            # Activity suggestion
            activity_level = st.session_state.health_data.get(
                "activity_level", "Moderately Active")
            if activity_level in ["Sedentary", "Lightly Active"]:
                suggestions.append({
                    "category": "Physical Activity",
                    "suggestion":
                    "Consider increasing your physical activity level. Even moderate activity like walking for 30 minutes most days can improve health outcomes for both diabetes and heart disease.",
                    "importance": "Medium"
                })

            # Meal timing for diabetes
            if has_diabetes:
                suggestions.append({
                    "category": "Meal Timing",
                    "suggestion":
                    "For better blood glucose control, try eating regular meals at consistent times each day. Avoid skipping meals and consider smaller, more frequent meals if that helps manage your blood sugar.",
                    "importance": "Medium"
                })

            # Weight management suggestion if applicable
            bmi = st.session_state.profile.get("bmi", 0)
            if bmi >= 25:
                suggestions.append({
                    "category": "Weight Management",
                    "suggestion":
                    f"With a BMI of {bmi:.1f}, focusing on gradual weight loss may help manage your health condition(s). Even a 5-10% reduction in weight can significantly improve health outcomes.",
                    "importance": "Medium"
                })

            # Display suggestions
            if not suggestions:
                st.info(
                    "Complete your profile, health data, and generate recommendations to receive personalized improvement suggestions."
                )
            else:
                # Sort suggestions by importance
                importance_order = {"High": 0, "Medium": 1, "Low": 2}
                suggestions.sort(
                    key=lambda x: importance_order[x["importance"]])

                # Display suggestions by category
                categories = set(s["category"] for s in suggestions)

                for category in categories:
                    category_suggestions = [
                        s for s in suggestions if s["category"] == category
                    ]

                    with st.expander(f"{category} Recommendations",
                                     expanded=True):
                        for suggestion in category_suggestions:
                            importance = suggestion["importance"]
                            if importance == "High":
                                st.markdown(
                                    f"**🔴 {suggestion['suggestion']}**")
                            elif importance == "Medium":
                                st.markdown(
                                    f"**🟠 {suggestion['suggestion']}**")
                            else:
                                st.markdown(
                                    f"**🟢 {suggestion['suggestion']}**")

                # General tips section
                with st.expander("General Nutrition Tips", expanded=False):
                    st.markdown("""
                    ### General Nutrition Tips
                    
                    **Stay Hydrated**
                    - Drink plenty of water throughout the day
                    - Limit sugary beverages and alcohol
                    
                    **Eat a Variety of Foods**
                    - Include different colored fruits and vegetables daily
                    - Incorporate various protein sources
                    
                    **Mindful Eating**
                    - Pay attention to hunger and fullness cues
                    - Eat slowly and without distractions
                    
                    **Food Preparation**
                    - Bake, grill, steam, or roast instead of frying
                    - Prepare meals at home when possible to control ingredients
                    
                    **Reading Labels**
                    - Check nutrition facts panels for sodium, added sugars, and saturated fat
                    - Be aware of serving sizes when comparing products
                    """)

# Footer
st.markdown("---")
st.markdown(
    "**NutriGuide** - AI-Powered Dietary Recommendations for Chronic Disease Management"
)
