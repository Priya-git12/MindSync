# pages/emotion_checkin.py
import streamlit as st
from components.ui import LottiePlayer
from ai import analyze_emotion
from utils import insert_session
from datetime import datetime

def show(lottie):
    st.markdown("<h2>Emotion Check-in</h2>", unsafe_allow_html=True)
    if lottie:
        LottiePlayer(lottie, height=220)
    st.markdown("How are you feeling right now?")
    mood = st.slider("", 0, 4, value=2, format="%d")
    note = st.text_area("Optional quick note / journal (short)", max_chars=300)
    if st.button("Save check-in"):
        # optional HF sentiment analysis
        sa = analyze_emotion(note or "")
        label = sa[0]['label'] if sa else "NEUTRAL"
        insert_session("data/mindsync.db", subject="Check-in", start_ts=datetime.now().isoformat(),
                       end_ts=datetime.now().isoformat(), duration_min=0, breaks_min=0, mood=mood, notes=f"{label}: {note}")
        st.success("Check-in saved — nice work!")
