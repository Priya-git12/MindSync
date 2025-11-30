# components/ui.py
import streamlit as st
from streamlit_lottie import st_lottie
import streamlit.components.v1 as components
import uuid

# Small helper to inject custom CSS
def inject_css(css: str):
    st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)

# Basic CSS to get the glass+neumorphism + animations look
BASE_CSS = """
:root{
  --card-bg: rgba(255,255,255,0.06);
  --glass-bg: rgba(255,255,255,0.04);
  --accent: linear-gradient(135deg,#a18cd1 0%,#fbc2eb 100%);
  --soft-shadow: 0 6px 18px rgba(15,15,20,0.12);
}
body { -webkit-font-smoothing:antialiased; font-family: 'Inter', sans-serif; }
.card {
  background: var(--glass-bg);
  border-radius: 16px;
  padding: 18px;
  box-shadow: var(--soft-shadow);
  backdrop-filter: blur(8px) saturate(120%);
  border: 1px solid rgba(255,255,255,0.06);
  transition: transform .18s ease, box-shadow .18s ease;
}
.card:hover { transform: translateY(-6px) scale(1.01); box-shadow: 0 12px 30px rgba(20,20,25,0.2); }
.pulse { animation: pulse 1.8s infinite; }
@keyframes slideUp { from { transform: translateY(14px); opacity: 0 } to { transform: translateY(0); opacity:1 } }
.fade-in { animation: slideUp .5s ease both; }
.button-primary {
  border-radius: 12px;
  padding: 10px 16px;
  background: var(--accent);
  color: #111;
  font-weight: 600;
  border: none;
  box-shadow: 0 6px 18px rgba(161,140,209,0.14);
}
.small-muted { color: rgba(220,220,220,0.6); font-size:12px; }
"""

inject_css(BASE_CSS)

# LottiePlayer
def LottiePlayer(lottie_json, height=240, key=None):
    if not lottie_json:
        st.write("Animation missing")
        return
    st_lottie(lottie_json, height=height, key=key or str(uuid.uuid4()))

# Sidebar navigation
def SidebarNav(options, current, logo=None):
    st.markdown("<div style='padding:10px 6px 0 6px'>", unsafe_allow_html=True)
    if logo:
        try:
            LottiePlayer(logo, height=120)
        except:
            pass
    st.markdown(f"<h3 style='margin:6px 0 4px'>MindSync</h3><div class='small-muted'>AI Study Companion</div>", unsafe_allow_html=True)
    st.markdown("<hr />", unsafe_allow_html=True)
    for label, page in options:
        active = (label == current)
        style = "font-weight:700;" if active else "opacity:.85;"
        if st.button(label, key=f"nav_{page}", help=label, on_click=_nav_click, args=(label,)):
            pass
    st.markdown("<hr />", unsafe_allow_html=True)

def _nav_click(label):
    import streamlit as st
    st.session_state.page = label

# Page container
class PageContainer:
    def __enter__(self):
        st.markdown("<div class='fade-in' style='padding:16px'>", unsafe_allow_html=True)
    def __exit__(self, exc_type, exc, tb):
        st.markdown("</div>", unsafe_allow_html=True)

# Theme switcher
def ThemeSwitcher():
    theme = st.radio("Theme", options=["Light", "Dark"], index=1)
    st.session_state.theme = theme
    if theme == "Dark":
        inject_css(":root{--glass-bg: rgba(10,10,12,0.42);} body { color: #EEE }")
    else:
        inject_css(":root{--glass-bg: rgba(255,255,255,0.7);} body { color: #111 }")

# Small UI components
def Card(title=None, body=None, footer=None, wide=False):
    cols = st.columns([1] if not wide else [1, 0.2])
    with cols[0]:
        st.markdown("<div class='card'>", unsafe_allow_html=True)
        if title:
            st.markdown(f"<h4 style='margin:4px 0'>{title}</h4>", unsafe_allow_html=True)
        if body:
            st.write(body)
        if footer:
            st.markdown(f"<div class='small-muted'>{footer}</div>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)
