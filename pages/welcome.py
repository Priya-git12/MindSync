# pages/welcome.py
import streamlit as st
from components.ui import LottiePlayer, Card

def show(lottie):
    st.markdown("<div style='display:flex;gap:18px;align-items:center'>", unsafe_allow_html=True)
    col1, col2 = st.columns([1,2])
    with col1:
        if lottie:
            LottiePlayer(lottie, height=300)
    with col2:
        st.markdown("<h1 style='margin:0'>Hey, I'm MindSync 👋</h1>", unsafe_allow_html=True)
        st.markdown("<p class='small-muted'>Your friendly AI study buddy — tracks sessions, suggests schedules, and keeps your streak alive.</p>", unsafe_allow_html=True)
        if st.button("Start a Quick Session", key="welcome_start"):
            st.session_state.page = "Start Session"
    st.markdown("</div>", unsafe_allow_html=True)
    Card(title="Quick Tips", body="""
- Use the Start Session screen for Pomodoro-style focus.
- Check-in your mood after each session (emoji slider).
- Visit Motivation for streak-based encouragements.
""", footer="Made with ❤️ • Glass + Neumorphism UI")
