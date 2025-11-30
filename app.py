# app.py
import streamlit as st
from pathlib import Path
import json
from components.ui import LottiePlayer, SidebarNav, ThemeSwitcher, PageContainer
from pages import welcome, dashboard, study_session, emotion_checkin, analytics, motivation, settings
from utils import init_db, load_mock_data

# Page config
st.set_page_config(page_title="MindSync — AI Study Companion", layout="wide", initial_sidebar_state="auto")

# Ensure data and DB exist
DATA_DIR = Path("data")
DATA_DIR.mkdir(exist_ok=True)
init_db("data/mindsync.db")
load_mock_data("data/mock_data.json")

# Load Lottie assets for quick global use
ASSETS_DIR = Path("assets")
def load_lottie_file(name):
    p = ASSETS_DIR / name
    if p.exists():
        return json.loads(p.read_text(encoding="utf-8"))
    return None

lottie_mascot = load_lottie_file("lottie_mascot.json")
lottie_timer = load_lottie_file("lottie_timer.json")
lottie_emotion = load_lottie_file("lottie_emotion.json")

# Session state init
if "page" not in st.session_state:
    st.session_state.page = "Welcome"
if "user" not in st.session_state:
    st.session_state.user = {"name": "Ishani", "streak": 4}

# Sidebar / bottom nav
with st.sidebar:
    SidebarNav(options=[
        ("Welcome", "welcome"),
        ("Dashboard", "dashboard"),
        ("Start Session", "study_session"),
        ("Emotion Check-in", "emotion_checkin"),
        ("Analytics", "analytics"),
        ("Motivation", "motivation"),
        ("Settings", "settings"),
    ], current=st.session_state.page, logo=lottie_mascot)
    ThemeSwitcher()

# Page routing
page = st.session_state.page

with PageContainer():
    if page == "Welcome":
        welcome.show(lottie_mascot)
    elif page == "Dashboard":
        dashboard.show(lottie_timer)
    elif page == "Start Session":
        study_session.show(lottie_timer)
    elif page == "Emotion Check-in":
        emotion_checkin.show(lottie_emotion)
    elif page == "Analytics":
        analytics.show()
    elif page == "Motivation":
        motivation.show()
    elif page == "Settings":
        settings.show()
    else:
        st.write("Page not found. Select from the sidebar.")
