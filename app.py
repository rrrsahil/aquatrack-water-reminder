"""AquaTrack: Streamlit UI. Business logic logic.py mein hai."""
import time
from datetime import datetime

import streamlit as st

from logic import get_manager

st.set_page_config(page_title="AquaTrack", page_icon="💧", layout="wide")
st.markdown("""
    <style>
    /* Hide Deploy button and 3-dots menu */
    .stAppDeployButton {display: none;}
    #MainMenu {visibility: hidden;}
    
    /* Optional: Hide the entire top header bar completely */
    header[data-testid="stHeader"] {display: none;}
    </style>
""", unsafe_allow_html=True)
manager = get_manager()

THEMES = {
    "dark": dict(bg="#030B1C", card="#08152E", text="#F1F5FF", muted="#9AA9C9",
                 accent="#3B82F6", line="#1B2D52", soft="#0E2458"),
    "light": dict(bg="#F3F6FD", card="#FFFFFF", text="#101D38", muted="#586886",
                  accent="#2563EB", line="#D8E1F2", soft="#E3ECFF"),
}
ICONS = {"home": "f015", "settings": "f013", "start": "f04b", "pause": "f04c",
         "resume": "f04b", "stop": "f04d", "drink": "f043", "reset": "f2ea",
         "save": "f0c7", "yes": "f00c", "no": "f00d"}


def restart_cycle():
    manager.cycle_start = time.monotonic()
    manager.seen_cycle = 0


def start():
    manager.start()
    restart_cycle()


def resume():
    manager.resume()
    restart_cycle()


def go(page):
    st.session_state.page = page


def save_settings():
    if st.session_state.interval != manager.get_status()["interval"]:
        manager.set_interval(st.session_state.interval)
        restart_cycle()
    manager.tracker.set_goal(st.session_state.goal)
    st.toast("Settings saved")


def html(markup):
    st.markdown(markup, unsafe_allow_html=True)


def inject_css(c, page):
    icons = "".join(f'.st-key-{k} button::before{{content:"\\{v}";}}' for k, v in ICONS.items())
    html(f"""<style>
@import url("https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.2/css/all.min.css");
.stApp, [data-testid="stHeader"] {{background:{c['bg']}; color:{c['text']};}}
[data-testid="stMainBlockContainer"] {{max-width:1200px; padding:3.5rem 2rem 2rem 250px;}}
.stApp :is(h2,h3), [data-testid="stWidgetLabel"] p, [data-testid="stHeader"] button {{color:{c['text']};}}
.st-key-nav {{position:fixed; left:0; top:0; bottom:0; width:220px; z-index:999991;
  padding:24px 14px; background:{c['card']}; border-right:1px solid {c['line']};}}
.brand {{font-size:24px; font-weight:800; margin-bottom:18px;}}
.brand span, .accent, .brand i {{color:{c['accent']};}}
.stButton button {{width:100%; min-height:46px; border-radius:11px; gap:8px; justify-content:center;
  background:{c['card']}; color:{c['text']}; border:1px solid {c['line']};}}
.stButton button:hover {{border-color:{c['accent']}; color:{c['accent']};}}
.stButton button:disabled {{opacity:.4;}}
.stButton button[kind="primary"] {{background:#2563EB; color:#fff; border:0;}}
.stButton button::before {{font-family:"Font Awesome 6 Free"; font-weight:900;}}
.st-key-{page} button {{background:{c['soft']};}}
.st-key-stop button::before {{color:#EF4444;}}
{icons}
.st-key-timer, .st-key-progress, .st-key-stats, .st-key-action, .st-key-form {{
  background:{c['card']}; border:1px solid {c['line']}; border-radius:16px; padding:18px;}}
.st-key-grid {{display:grid !important; gap:16px; grid-template-columns:1.1fr 1fr;
  grid-template-areas:"timer progress" "timer stats" "action action";}}
.st-key-grid > * {{width:100% !important; min-width:0;}}
.st-key-grid > :is(.st-key-timer, :has(.st-key-timer)) {{grid-area:timer;}}
.st-key-grid > :is(.st-key-progress, :has(.st-key-progress)) {{grid-area:progress;}}
.st-key-grid > :is(.st-key-stats, :has(.st-key-stats)) {{grid-area:stats;}}
.st-key-grid > :is(.st-key-action, :has(.st-key-action)) {{grid-area:action;}}
[data-testid="stHorizontalBlock"] {{flex-wrap:nowrap; gap:8px;}}
[data-testid="stColumn"] {{min-width:0;}}
.center {{text-align:center;}} .muted {{color:{c['muted']}; font-size:13px;}}
.ring, .donut {{border-radius:50%; display:grid; place-items:center; margin:10px auto;}}
.ring {{width:230px; height:230px;}} .donut {{width:120px; height:120px; margin:0;}}
.hole {{border-radius:50%; background:{c['card']}; display:flex; flex-direction:column;
  align-items:center; justify-content:center;}}
.ring .hole {{width:204px; height:204px;}} .donut .hole {{width:96px; height:96px; font-size:24px;}}
.time {{font-size:44px; font-weight:800; font-variant-numeric:tabular-nums;}}
.row {{display:flex; align-items:center; justify-content:space-evenly; gap:12px;}}
.stats {{display:grid; grid-template-columns:repeat(3,1fr); text-align:center;}}
.stats b {{display:block; font-size:24px;}} .stats i {{color:{c['accent']}; font-size:20px;}}
[data-testid="stNumberInput"] :is(input, button, [data-baseweb]) {{background:{c['card']}; color:{c['text']};}}
@media (max-width:768px) {{
  [data-testid="stMainBlockContainer"] {{padding:0rem .8rem 110px;}}
  .st-key-nav {{top:auto; right:0; width:auto; flex-direction:row; align-items:center;
    padding:10px 10px calc(10px + env(safe-area-inset-bottom));
    border:0; border-top:1px solid {c['line']};}}
  .st-key-nav > * {{flex:1; width:auto !important; min-width:0;}}
  .st-key-nav > :has(.brand) {{display:none;}}
  .st-key-grid {{grid-template-columns:1fr; grid-template-areas:"timer" "stats" "action" "progress";}}
}}
</style>""")


@st.fragment(run_every="1s")
def timer(c):
    status = manager.get_status()
    total = status["interval"] * 60
    fraction, label, note = 0.0, "--:--", "Reminder stopped"

    if status["paused"]:
        label, note = "Paused", "Reminder paused"
    elif status["active"]:
        cycle, passed = divmod(int(time.monotonic() - manager.cycle_start), total)
        hours, rest = divmod(total - passed, 3600)
        label = f"{rest // 60:02}:{rest % 60:02}"
        if hours:
            label = f"{hours}:{label}"
        fraction, note = passed / total, "Next reminder in"
        if cycle > manager.seen_cycle:
            html('<h3 class="center">Time to drink!</h3>')
            left, right = st.columns(2)
            drank = left.button("I drank", key="yes", type="primary")
            if drank or right.button("Dismiss", key="no"):
                if drank:
                    manager.tracker.add_glass()
                manager.seen_cycle = cycle
                st.rerun()

    html(f'<div class="center">{note}</div>'
         f'<div class="ring" style="background:conic-gradient({c["accent"]} {fraction * 360}deg,'
         f'{c["line"]} 0)"><div class="hole"><i class="fa-solid fa-droplet fa-2x accent"></i>'
         f'<div class="time">{label}</div></div></div>'
         f'<div class="center muted"><i class="fa-regular fa-bell"></i> '
         f'Every {status["interval"]} minutes</div>')


def home(c):
    hour = datetime.now().hour
    greet = "Morning" if hour < 12 else "Afternoon" if hour < 17 else "Evening"
    html(f'<h2>Good {greet}! 👋</h2><p class="muted">{datetime.now():%b %d, %Y}. '
         "Let's reach your hydration goal today.</p>")

    status, data = manager.get_status(), manager.tracker.get_data()
    glasses, goal = data["glasses"], data["goal"]
    percent = min(round(glasses / goal * 100), 100)
    remaining = max(goal - glasses, 0)

    with st.container(key="grid"):
        with st.container(key="timer"):
            timer(c)
            a, b, d = st.columns(3)
            a.button("Start", key="start", on_click=start, disabled=status["active"])
            if status["paused"]:
                b.button("Resume", key="resume", on_click=resume)
            else:
                b.button("Pause", key="pause", on_click=manager.pause, disabled=not status["active"])
            d.button("Stop", key="stop", on_click=manager.stop, disabled=not status["active"])
        with st.container(key="progress"):
            html(f'<b>Today\'s Progress</b><div class="row">'
                 f'<div class="donut" style="background:conic-gradient({c["accent"]} '
                 f'{min(percent, 100) * 3.6}deg,{c["line"]} 0)"><div class="hole">{percent}%</div></div>'
                 f'<div><span class="muted">Goal</span><br><b>{goal}</b> Glasses<br>'
                 f'<span class="muted">Completed</span><br><b>{glasses}</b> Glasses</div></div>')
        with st.container(key="stats"):
            items = [("glass-water", f"{glasses}/{goal}", "Glasses"),
                     ("chart-line", f"{percent}%", "Progress"),
                     ("bullseye", max(goal - glasses, 0), "Remaining")]
            html('<div class="stats">' + "".join(
                f'<div><i class="fa-solid fa-{i}"></i><b>{v}</b><span class="muted">{n}</span></div>'
                for i, v, n in items) + "</div>")
        with st.container(key="action"):
            st.button("Drink a Glass", key="drink", type="primary", on_click=manager.tracker.add_glass)
            st.button("Reset Today", key="reset", on_click=manager.tracker.reset)


def settings():
    html("<h2>Settings</h2>")
    with st.container(key="form"):
        st.number_input("Reminder every (minutes)", 1, 1440,
                        value=manager.get_status()["interval"], key="interval")
        st.number_input("Daily goal (glasses)", 1, 100,
                        value=manager.tracker.get_data()["goal"], key="goal")
        st.button("Save settings", key="save", type="primary", on_click=save_settings)


def main():
    if not hasattr(manager, "cycle_start"):
        restart_cycle()
    page = st.session_state.setdefault("page", "home")

    with st.container(key="nav"):
        html('<div class="brand"><i class="fa-solid fa-droplet"></i> Aqua<span>Track</span></div>')
        st.button("Home", key="home", on_click=go, args=("home",))
        st.button("Settings", key="settings", on_click=go, args=("settings",))
        dark = st.toggle("Dark", value=True, key="dark")

    colors = THEMES["dark" if dark else "light"]
    inject_css(colors, page)
    if page == "home":
        home(colors)
    else:
        settings()


main()