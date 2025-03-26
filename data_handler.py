import streamlit as st
from datetime import datetime

def initialize_session_state():
    """Initialize the session state variables if they don't exist"""
    if "profile" not in st.session_state:
        st.session_state.profile = {}
    
    if "health_data" not in st.session_state:
        st.session_state.health_data = {}
    
    if "dietary_prefs" not in st.session_state:
        st.session_state.dietary_prefs = {}
    
    if "recommendations" not in st.session_state:
        st.session_state.recommendations = []

def save_user_profile(profile_data):
    """Save user profile data to session state"""
    st.session_state.profile = profile_data

def save_health_data(health_data):
    """Save health data to session state"""
    st.session_state.health_data = health_data

def save_dietary_preferences(dietary_prefs):
    """Save dietary preferences to session state"""
    st.session_state.dietary_prefs = dietary_prefs

def get_user_profile():
    """Retrieve user profile from session state"""
    return st.session_state.profile

def get_health_data():
    """Retrieve health data from session state"""
    return st.session_state.health_data

def get_dietary_preferences():
    """Retrieve dietary preferences from session state"""
    return st.session_state.dietary_prefs

def get_recommendations():
    """Retrieve recommendations from session state"""
    return st.session_state.recommendations

def save_recommendations(recommendations):
    """Save recommendations to session state"""
    st.session_state.recommendations = recommendations

def clear_session_data():
    """Clear all session data"""
    st.session_state.profile = {}
    st.session_state.health_data = {}
    st.session_state.dietary_prefs = {}
    st.session_state.recommendations = []
