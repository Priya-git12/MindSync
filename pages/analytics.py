# pages/analytics.py
import streamlit as st
from utils import fetch_sessions, generate_schedule
from components.charts import weekly_sessions_chart, focus_line_chart
import pandas as pd

def show():
    st.markdown("<h2>Analytics</h2>", unsafe_allow_html=True)
    sessions = fetch_sessions("data/mindsync.db", since_days=30)
    if not sessions:
        st.info("No data yet — start a session to see analytics.")
        return
    df = pd.DataFrame([{"date": s["start_ts"][:10], "minutes": s["duration_min"]} for s in sessions])
    df = df.groupby("date").sum().reset_index().sort_values("date")
    st.plotly_chart(weekly_sessions_chart(df), use_container_width=True)

    # Fake focus timeline
    timeline = pd.DataFrame([{"ts": s["start_ts"][:16], "score": max(30, min(100, s["duration_min"] + (s["mood"]*10)))} for s in sessions])
    st.plotly_chart(focus_line_chart(timeline), use_container_width=True)

    st.markdown("### Suggested weekly schedule")
    schedule = generate_schedule(None)
    for day in schedule:
        st.markdown(f"**{day['date']}**")
        for b in day['blocks']:
            st.markdown(f"- {b['start'][11:16]} • {b['duration']} min • {b['subject']}")
