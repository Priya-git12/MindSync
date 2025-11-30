# pages/motivation.py
import streamlit as st
from ai import craft_motivation
from components.ui import Card
import random

def show():
    name = st.session_state.user.get("name", "Friend")
    streak = st.session_state.user.get("streak", 0)
    mood_label = "POSITIVE" if streak >= 3 else "NEUTRAL"
    text = craft_motivation(name, streak, mood_label)
    Card(title="Your Daily Boost", body=text)
    if st.button("Get a new quote"):
        quotes = [
            "Small, consistent steps beat rare heroic actions.",
            "One focused 25-min block > 3 hours of distracted studying.",
            "Celebrate a tiny win: you earned it!"
        ]
        st.success(random.choice(quotes))
    st.markdown("<h4>Streaks</h4>", unsafe_allow_html=True)
    st.metric("Current streak (days)", streak)
    if st.button("Celebrate streak"):
        st.balloons()
