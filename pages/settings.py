# pages/settings.py
import streamlit as st

def show():
    st.markdown("<h2>Settings</h2>", unsafe_allow_html=True)
    st.checkbox("Notifications (coming soon)", value=True)
    st.selectbox("Default theme", ["Dark","Light"], index=0)
    st.markdown("Privacy: Data stored locally (SQLite). No cloud sync in starter.")
