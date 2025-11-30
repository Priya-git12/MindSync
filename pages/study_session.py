# pages/study_session.py
import streamlit as st
from datetime import datetime, timedelta
from utils import insert_session
from components.ui import Card, LottiePlayer

def show(lottie):
    st.markdown("<h2>Start Study Session</h2>", unsafe_allow_html=True)
    with st.form("session_form"):
        subject = st.selectbox("Subject / Task", ["DSA","Math","Project","Revision","Other"])
        duration = st.selectbox("Planned duration (min)", [25,30,45,60,90])
        auto_pomodoro = st.checkbox("Use Pomodoro (25/5)", value=False)
        notes = st.text_area("Quick notes / goal for this session", max_chars=300)
        start = st.form_submit_button("Start")
    if start:
        st.session_state.session_active = True
        st.session_state.session_start = datetime.now()
        st.session_state.session_subject = subject
        st.session_state.session_duration = duration
        st.session_state.session_notes = notes
        st.success(f"Session started: {subject} • {duration} min")
    if st.session_state.get("session_active"):
        st.markdown("<div class='card'>", unsafe_allow_html=True)
        st.write(f"**Active:** {st.session_state.session_subject}")
        if lottie:
            LottiePlayer(lottie, height=180)
        stop = st.button("Stop Session")
        pause = st.button("Pause / Resume")
        st.markdown("</div>", unsafe_allow_html=True)
        if stop:
            start_ts = st.session_state.session_start.isoformat()
            end_ts = datetime.now().isoformat()
            duration_min = int((datetime.now() - st.session_state.session_start).total_seconds()/60)
            insert_session("data/mindsync.db", st.session_state.session_subject, start_ts, end_ts, duration_min, breaks_min=0, mood=2, notes=st.session_state.session_notes or "")
            st.session_state.session_active = False
            st.success("Session saved!")
