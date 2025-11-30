# components/charts.py
import plotly.graph_objects as go
import pandas as pd

def weekly_sessions_chart(df):
    # df expected columns: date, minutes
    fig = go.Figure()
    fig.add_trace(go.Bar(
        x=df['date'],
        y=df['minutes'],
        hovertemplate="%{y} mins<br>%{x}"
    ))
    fig.update_layout(
        margin=dict(l=10, r=10, t=20, b=10),
        height=260,
        template="plotly_dark",
        yaxis_title="Minutes"
    )
    return fig

def focus_line_chart(df):
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=df['ts'], y=df['score'], mode='lines+markers', line=dict(width=3)))
    fig.update_layout(margin=dict(l=10,r=10,t=20,b=10), height=260, template="plotly_dark", yaxis_title="Focus")
    return fig
