import streamlit as st
from pathlib import Path
from modules.character_guide import (
    apply_castle_background,
    load_asset_data_uri,
    render_character_guide,
)

# =====================================
# PAGE CONFIGURATION
# =====================================

st.set_page_config(
    page_title="Career Navigator",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =====================================
# PROJECT PATH & GLOBAL CSS
# =====================================

BASE_DIR = Path(__file__).parent
CSS_FILE = BASE_DIR / "assets" / "style.css"

if CSS_FILE.exists():
    css = CSS_FILE.read_text(encoding="utf-8")
    st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)

apply_castle_background()

# =====================================
# ADDITIONAL HOMEPAGE STYLING
# =====================================

st.markdown("""
<style>
.home-section-title {
    font-family: 'Playfair Display', Georgia, serif;
    color: #ffffff;
    font-size: 25px;
    font-weight: 700;
    margin-top: 14px;
    margin-bottom: 14px;
    text-align: center;
    text-shadow: 0 0 14px rgba(255, 255, 255, 0.25), 0 2px 12px rgba(4, 7, 22, 0.85);
}

.home-section-description {
    color: #d6defa;
    font-size: 14px;
    margin-top: -8px;
    margin-bottom: 18px;
    text-align: center;
}

.home-support-text {
    text-align: center;
    padding-top: 8px;
    color: #f5c96b;
    font-size: 13px;
    font-weight: 600;
}

.st-key-home_get_started button {
    min-height: 48px !important;
    font-size: 16px !important;
    font-weight: 800 !important;
}

.footer {
    margin-top: 36px;
    padding: 20px;
    text-align: center;
    color: #aebae6;
    font-size: 13px;
    line-height: 1.7;
    border-top: 1px solid rgba(245, 201, 107, 0.20);
}
</style>
""", unsafe_allow_html=True)

# =====================================
# SIDEBAR NAVIGATION (REFERENCE-MATCHED)
# =====================================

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

# =====================================
# 2-COLUMN HERO (FULL-BODY NIB LEFT + SHINY 2-LINE HERO RIGHT)
# =====================================

hero_left, hero_right = st.columns([1.08, 1.32], vertical_alignment="center")

with hero_left:
    render_character_guide(
        "nib",
        message="Hey there, future wizard! ✨ Click <b>Get Started</b> to begin your Career Assessment, or use <b>Retrieve My Profile</b> if you already have a Profile ID!",
        hero_mode=True
    )

with hero_right:
    st.html("""
    <div class="hero-right">
        <h1>Discover Your Path.<br><span>Build Your Future.</span></h1>
        <div class="hero-gold-divider">✦</div>
        <p>
            Explore career opportunities, understand the skills you need,
            and create a personalized learning roadmap based on your
            interests, education and abilities.
        </p>
    </div>
    """)

    btn_pad_l, btn_center, btn_pad_r = st.columns([1, 2, 1])
    with btn_center:
        if st.button("🚀 Get Started →", use_container_width=True, key="home_get_started"):
            st.switch_page("pages/1_Career_Assessment.py")

    st.markdown(
        '<div class="home-support-text">✦ No login required · Start exploring your career options</div>',
        unsafe_allow_html=True
    )

# =====================================
# FEATURES SECTION (TRANSPARENT 3D ILLUSTRATIONS)
# =====================================

st.markdown(
    '<div class="home-section-title">✦ Explore Your Career Possibilities ✦</div>',
    unsafe_allow_html=True
)

compass_src = load_asset_data_uri("ref_assets/icon_compass.png")
crystal_src = load_asset_data_uri("ref_assets/icon_crystal_books.png")
hat_src = load_asset_data_uri("ref_assets/icon_hat_scroll.png")

col1, col2, col3 = st.columns(3, gap="medium")

with col1:
    img_html = f'<img class="feature-img-icon" src="{compass_src}" alt="Compass" />' if compass_src else ""
    st.html(f"""
    <div class="feature-card">
        {img_html}
        <div class="feature-body">
            <h3>Career Discovery</h3>
            <p>Explore career paths based on your interests, education and existing skills.</p>
        </div>
        <div class="card-arrow-badge">→</div>
    </div>
    """)

with col2:
    img_html = f'<img class="feature-img-icon" src="{crystal_src}" alt="Crystal Ball" />' if crystal_src else ""
    st.html(f"""
    <div class="feature-card">
        {img_html}
        <div class="feature-body">
            <h3>Skill Gap Analysis</h3>
            <p>Understand which skills you already have and which skills you need to develop.</p>
        </div>
        <div class="card-arrow-badge">→</div>
    </div>
    """)

with col3:
    img_html = f'<img class="feature-img-icon" src="{hat_src}" alt="Wizard Hat" />' if hat_src else ""
    st.html(f"""
    <div class="feature-card">
        {img_html}
        <div class="feature-body">
            <h3>Learning Roadmap</h3>
            <p>Follow a structured learning path with useful courses and practical projects.</p>
        </div>
        <div class="card-arrow-badge">→</div>
    </div>
    """)

# =====================================
# HOW IT WORKS SECTION (TRANSPARENT 3D STEP ICONS)
# =====================================

st.markdown(
    """
    <div class="home-section-title">✦ How It Works ✦</div>
    <div class="home-section-description">A simple process to help you plan your next steps.</div>
    """,
    unsafe_allow_html=True
)

book_src = load_asset_data_uri("ref_assets/step_book.png")
orb_src = load_asset_data_uri("ref_assets/step_orb.png")
scroll_src = load_asset_data_uri("ref_assets/step_scroll.png")

step1, step2, step3 = st.columns(3, gap="medium")

with step1:
    img_html = f'<img class="step-img-icon" src="{book_src}" alt="Book" />' if book_src else ""
    st.html(f"""
    <div class="step-card">
        <div class="step-pill-top">STEP 01</div>
        {img_html}
        <div>
            <h3>Share Your Profile</h3>
            <p>Enter your education, interests, skills and available study hours.</p>
        </div>
    </div>
    """)

with step2:
    img_html = f'<img class="step-img-icon" src="{orb_src}" alt="Crystal Orb" />' if orb_src else ""
    st.html(f"""
    <div class="step-card">
        <div class="step-pill-top">STEP 02</div>
        {img_html}
        <div>
            <h3>Discover Careers</h3>
            <p>Explore career recommendations matched to your profile.</p>
        </div>
    </div>
    """)

with step3:
    img_html = f'<img class="step-img-icon" src="{scroll_src}" alt="Scroll" />' if scroll_src else ""
    st.html(f"""
    <div class="step-card">
        <div class="step-pill-top">STEP 03</div>
        {img_html}
        <div>
            <h3>Plan Your Journey</h3>
            <p>Explore the skills, education and projects needed for your chosen career.</p>
        </div>
    </div>
    """)

# =====================================
# FOOTER
# =====================================

st.html("""
<div class="footer">
    AI Career Navigator · Explore. Learn. Grow.<br><br>
    Helping students make informed career decisions.
</div>
""")