import base64
from pathlib import Path
import streamlit as st


def apply_castle_background(bg_filename: str = "bg_castle.jpg") -> None:
    """Applies the chosen background image to the main page and blends sidebar_castle.jpg at the bottom of the sidebar."""
    base_dir = Path(__file__).resolve().parent.parent
    bg_path = base_dir / "assets" / bg_filename
    if not bg_path.exists():
        bg_path = base_dir / "assets" / "bg_castle.jpg"
    sidebar_bg_path = base_dir / "assets" / "ref_assets" / "sidebar_castle.jpg"

    css_parts = []
    if bg_path.exists():
        encoded = base64.b64encode(bg_path.read_bytes()).decode("utf-8")
        css_parts.append(f"""
html, body, .stApp, [data-testid="stAppViewContainer"] {{
    background-image:
        linear-gradient(180deg, rgba(8, 12, 34, 0.34) 0%, rgba(10, 14, 38, 0.58) 65%, rgba(8, 12, 32, 0.82) 100%),
        url("data:image/jpeg;base64,{encoded}") !important;
    background-size: cover !important;
    background-position: center top !important;
    background-attachment: fixed !important;
    background-repeat: no-repeat !important;
}}
""")

    if sidebar_bg_path.exists():
        sb_encoded = base64.b64encode(sidebar_bg_path.read_bytes()).decode("utf-8")
        css_parts.append(f"""
section[data-testid="stSidebar"] {{
    background-color: #090e24 !important;
    background-image:
        linear-gradient(180deg, #090e24 0%, #0d1433 56%, rgba(13, 20, 51, 0.45) 76%, rgba(13, 20, 51, 0.05) 100%),
        url("data:image/jpeg;base64,{sb_encoded}") !important;
    background-size: 100% auto !important;
    background-position: bottom center !important;
    background-repeat: no-repeat !important;
}}
""")

    if css_parts:
        st.markdown("<style>" + "\n".join(css_parts) + "</style>", unsafe_allow_html=True)


def render_sidebar() -> None:
    """Renders the identical Career Navigator sidebar across every page."""
    with st.sidebar:
        st.markdown(
            '<div class="sidebar-brand">🎯 Career <span>Navigator</span></div>'
            '<div class="sidebar-tagline">Your career planning companion</div>',
            unsafe_allow_html=True,
        )

        st.markdown('<div class="sidebar-gold-divider">✦</div>', unsafe_allow_html=True)
        st.markdown('<div class="sidebar-gold-heading">✦ Navigation</div>', unsafe_allow_html=True)

        st.page_link("app.py", label="Home", icon="🏠")
        st.page_link("pages/1_Career_Assessment.py", label="Career Assessment", icon="📝")
        st.page_link("pages/3_Career_Recommendations.py", label="Career Recommendations", icon="🎯")
        st.page_link("pages/7_Learning_Roadmap.py", label="Learning Roadmap", icon="🗺️")
        st.page_link("pages/8_Education_Explorer.py", label="Education Explorer", icon="🎓")
        st.page_link("pages/4_Career_Explorer.py", label="Career Explorer", icon="🔍")
        st.page_link("pages/2_Retrieve_Profile.py", label="Retrieve My Profile", icon="👤")

        st.markdown('<div class="sidebar-gold-divider">✦</div>', unsafe_allow_html=True)
        st.markdown('<div class="sidebar-gold-heading">✦ Your Journey</div>', unsafe_allow_html=True)
        st.caption("Discover. Develop. Achieve.")


def load_asset_data_uri(relative_path: str) -> str:
    """Loads any image in assets/ as a base64 data URI for reliable HTML rendering."""
    base_dir = Path(__file__).resolve().parent.parent
    p = base_dir / "assets" / relative_path
    if not p.exists():
        return ""
    ext = p.suffix.lower().lstrip(".")
    mime = "jpeg" if ext in ("jpg", "jpeg") else ext
    encoded = base64.b64encode(p.read_bytes()).decode("utf-8")
    return f"data:image/{mime};base64,{encoded}"


CHARACTER_META = {
    "nib": (
        "Nib · The Magical Guide",
        "nib_fly.png",
        "🪄",
        "Hey there, future wizard! ✨ Click <b>Get Started</b> to begin your Career Assessment, or use <b>Retrieve My Profile</b> if you already have a Profile ID!"
    ),
    "orion": (
        "Orion · The Academy Apprentice",
        "orion_fly.png",
        "🧭",
        "Fill in your details below to discover your career recommendations—then click <b>Submit and Save Assessment</b>!"
    ),
    "astra": (
        "Astra · The Knowledge Keeper",
        "astra_fly.png",
        "🔮",
        "Let's decode your matches! Explore each career's skill fit, growth outlook, and education pathways."
    ),
    "rune": (
        "Rune · The Path Finder",
        "rune_fly.png",
        "📜",
        "Ready to chart your course? Enter your Profile ID or pick a target career to generate your roadmap!"
    ),
    "lyra": (
        "Lyra · The Dean of Degrees",
        "lyra_fly.png",
        "🎓",
        "Explore degrees, course durations, and colleges across India right here in the Academic Hall! 🎓"
    ),
    "zane": (
        "Zane · The Realm Explorer",
        "zane_fly.png",
        "🔭",
        "Step into any career portal below to inspect skills, salaries, and growth paths! 🔭"
    ),
    "sera": (
        "Sera · The Archive Keeper",
        "sera_fly.png",
        "🦉",
        "Welcome back! Enter your Profile ID below to summon and update your saved assessment! 🦉"
    ),
    "ember": (
        "Ember · The Progress Phoenix",
        "ember_fly.png",
        "🔥",
        "Every master started at Phase 1. Take it week by week—each skill brings you closer!"
    ),
}


def _load_character_src(filename: str, fallback_emoji: str) -> str:
    src = load_asset_data_uri(f"characters/{filename}")
    if src:
        return src
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 120"><text x="60" y="78" font-size="64" text-anchor="middle">{fallback_emoji}</text></svg>'
    return "data:image/svg+xml;base64," + base64.b64encode(svg.encode("utf-8")).decode("utf-8")


def render_character_guide(character_key: str, message: str = "", hero_mode: bool = False, small_hero: bool = False) -> None:
    """
    Renders a full-body transparent character cutout that swoops/swings onto the screen.
    hero_mode=True places it inline; small_hero=True uses a compact 235px height for inner pages.
    """
    key = character_key.lower()
    name, filename, emoji, default_msg = CHARACTER_META.get(key, CHARACTER_META["nib"])
    text = message or default_msg
    img_src = _load_character_src(filename, emoji)
    wrapper_class = "magic-hero-guide" if hero_mode else "magic-floating-guide"
    if hero_mode and small_hero:
        img_class = "magic-hero-cutout-sm"
    elif hero_mode:
        img_class = "magic-hero-cutout"
    else:
        img_class = "magic-character-cutout"
    toggle_id = f"guide_close_{key}"

    html_block = (
        f'<div class="{wrapper_class}">'
        f'<img class="{img_class}" src="{img_src}" alt="{name}" />'
        f'<input type="checkbox" id="{toggle_id}" class="magic-guide-close-toggle" />'
        f'<div class="magic-guide-bubble">'
        f'<label for="{toggle_id}" class="magic-guide-close-btn" title="Dismiss tip">&times;</label>'
        f'<div class="magic-guide-name">{name}</div>'
        f'<div>{text}</div>'
        f'</div>'
        f'</div>'
    )
    st.markdown(html_block, unsafe_allow_html=True)