# pages/dashboard.py
import streamlit as st
import pandas as pd
from components.ui import Card
from components.charts import weekly_sessions_chart
from utils import fetch_sessions
import plotly.graph_objs as go
from datetime import datetime

def show(lottie):
    st.markdown("<h2>Today's Overview</h2>", unsafe_allow_html=True)
    sessions = fetch_sessions("data/mindsync.db", since_days=7)
    if not sessions:
        st.info("No sessions yet — start your first study session!")
        return
    # Summary
    total_min = sum(s['duration_min'] for s in sessions)
    avg_session = int(total_min / (len(sessions) or 1))
    cols = st.columns(3)
    cols[0].metric("Total this week (min)", total_min)
    cols[1].metric("Sessions", len(sessions))
    cols[2].metric("Average session (min)", avg_session)

    # Weekly bar chart
    # Build dataframe (mock grouping)
    df = pd.DataFrame([{"date": s["start_ts"][:10], "minutes": s["duration_min"]} for s in sessions])
    df = df.groupby("date").sum().reset_index().sort_values("date")
    fig = weekly_sessions_chart(df)
    st.plotly_chart(fig, use_container_width=True)

    # Recent sessions list
    st.markdown("<h4>Recent Sessions</h4>", unsafe_allow_html=True)
    for s in sessions[:5]:
        st.markdown(f"<div class='card'><b>{s['subject']}</b> — {s['duration_min']} min • <span class='small-muted'>{s['start_ts'][:16]}</span></div>", unsafe_allow_html=True)
