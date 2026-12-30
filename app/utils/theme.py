"""Vibrant custom CSS theme and reusable hero/card components for Streamlit."""

import streamlit as st

CUSTOM_CSS = """
<style>
/* Page canvas subtle mesh tint */
.stApp {
    background: linear-gradient(180deg, #f8fafc 0%, #eef2ff 55%, #fdf2f8 100%);
}

/* Vibrant dark-indigo gradient sidebar */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #1e1b4b 0%, #312e81 55%, #581c87 100%);
    color: #f8fafc;
}
section[data-testid="stSidebar"] * {
    color: #f1f5f9 !important;
}
section[data-testid="stSidebar"] .stSlider label,
section[data-testid="stSidebar"] .stCaption {
    color: #cbd5e1 !important;
}
section[data-testid="stSidebar"] code {
    background-color: rgba(15, 23, 42, 0.65) !important;
    color: #fde68a !important;
    border: 1px solid rgba(255, 255, 255, 0.18);
    border-radius: 5px;
    padding: 0.1rem 0.35rem;
}

/* Colorful gradient hero banner */
.hero-banner {
    background: linear-gradient(135deg, #4f46e5 0%, #7c3aed 50%, #ec4899 100%);
    padding: 1.6rem 2rem;
    border-radius: 18px;
    color: #ffffff;
    box-shadow: 0 12px 28px rgba(99, 102, 241, 0.28);
    margin-bottom: 1.5rem;
}
.hero-banner h1 {
    margin: 0 0 0.35rem 0;
    font-size: 2.0rem;
    font-weight: 800;
    color: #ffffff !important;
    letter-spacing: -0.02em;
}
.hero-banner p {
    margin: 0;
    font-size: 1.02rem;
    color: rgba(255, 255, 255, 0.92);
}

/* Metric cards with vibrant top accent bar */
div[data-testid="stMetric"] {
    background: #ffffff;
    border-radius: 14px;
    padding: 1rem 1.15rem;
    border-top: 4px solid #6366f1;
    box-shadow: 0 6px 18px rgba(15, 23, 42, 0.07);
    transition: transform 0.18s ease, box-shadow 0.18s ease;
}
div[data-testid="stMetric"]:hover {
    transform: translateY(-2px);
    box-shadow: 0 10px 24px rgba(99, 102, 241, 0.16);
}
div[data-testid="column"]:nth-child(4n+1) div[data-testid="stMetric"] { border-top-color: #6366f1; }
div[data-testid="column"]:nth-child(4n+2) div[data-testid="stMetric"] { border-top-color: #ec4899; }
div[data-testid="column"]:nth-child(4n+3) div[data-testid="stMetric"] { border-top-color: #10b981; }
div[data-testid="column"]:nth-child(4n+4) div[data-testid="stMetric"] { border-top-color: #f59e0b; }

div[data-testid="stMetricValue"] {
    font-weight: 800;
    color: #1e1b4b;
}

/* Vibrant gradient primary buttons */
.stButton > button[kind="primary"],
.stFormSubmitButton > button,
.stDownloadButton > button[kind="primary"] {
    background: linear-gradient(135deg, #4f46e5 0%, #9333ea 55%, #ec4899 100%) !important;
    color: #ffffff !important;
    border: none !important;
    border-radius: 10px !important;
    font-weight: 700 !important;
    padding: 0.55rem 1.2rem !important;
    box-shadow: 0 6px 16px rgba(124, 58, 237, 0.30) !important;
}
.stButton > button[kind="primary"]:hover,
.stFormSubmitButton > button:hover,
.stDownloadButton > button[kind="primary"]:hover {
    filter: brightness(1.07);
    transform: translateY(-1px);
}

/* Colorful pill tabs */
button[data-baseweb="tab"] {
    background: #ffffff;
    border-radius: 10px 10px 0 0;
    padding: 0.55rem 1.1rem;
    font-weight: 600;
    color: #475569;
    margin-right: 4px;
}
button[data-baseweb="tab"][aria-selected="true"] {
    background: linear-gradient(135deg, #6366f1 0%, #a855f7 100%) !important;
    color: #ffffff !important;
}

/* Team cards */
.team-card {
    background: #ffffff;
    border-radius: 14px;
    padding: 1rem 1.1rem;
    border-left: 5px solid var(--accent, #6366f1);
    box-shadow: 0 6px 16px rgba(15, 23, 42, 0.06);
}
.team-card .name {
    font-size: 1.05rem;
    font-weight: 700;
    color: #0f172a;
    margin-bottom: 0.2rem;
}
.team-card .badge {
    display: inline-block;
    padding: 0.15rem 0.55rem;
    border-radius: 999px;
    font-size: 0.8rem;
    font-weight: 600;
    color: #ffffff;
    background: var(--accent, #6366f1);
}

/* Info / form container cards */
div[data-testid="stForm"] {
    background: #ffffff;
    border-radius: 16px;
    padding: 1.25rem;
    border: 1px solid #e0e7ff;
    box-shadow: 0 8px 20px rgba(99, 102, 241, 0.08);
}
</style>
"""


def apply_custom_theme() -> None:
    """Inject the vibrant custom CSS into the active Streamlit page."""
    st.markdown(CUSTOM_CSS, unsafe_allow_html=True)


def render_hero(title: str, subtitle: str) -> None:
    """Render a full-width vibrant gradient hero header."""
    st.markdown(
        f"""
        <div class="hero-banner">
            <h1>{title}</h1>
            <p>{subtitle}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_team_cards() -> None:
    """Render colorful research team member cards."""
    members = [
        ("Yousef Koriem (Khaled)", "ID: 230399", "#6366f1"),
        ("Ahmed Maher", "ID: 230429", "#ec4899"),
        ("Yousef Rady", "ID: 230400", "#10b981"),
        ("Ahmed Badawy", "Pre-master", "#f59e0b"),
    ]
    cols = st.columns(4)
    for col, (name, role, accent) in zip(cols, members):
        col.markdown(
            f"""
            <div class="team-card" style="--accent: {accent};">
                <div class="name">{name}</div>
                <span class="badge">{role}</span>
            </div>
            """,
            unsafe_allow_html=True,
        )
