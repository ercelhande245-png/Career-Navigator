
import streamlit as st
from pathlib import Path

# =====================================
# PAGE CONFIGURATION
# =====================================

st.set_page_config(
    page_title="AI Career Navigator",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =====================================
# PROJECT PATH
# =====================================

BASE_DIR = Path(__file__).parent
CSS_FILE = BASE_DIR / "assets" / "style.css"

# =====================================
# LOAD CUSTOM CSS
# =====================================

if CSS_FILE.exists():
    css = CSS_FILE.read_text(encoding="utf-8")

    st.markdown(
        f"<style>{css}</style>",
        unsafe_allow_html=True
    )

# =====================================
# ADDITIONAL HOMEPAGE STYLING
# =====================================

st.markdown("""
<style>

/* Sidebar heading */
section[data-testid="stSidebar"] h2 {
    color: #ffffff !important;
    font-size: 23px !important;
    font-weight: 750 !important;
}

/* Sidebar caption */
section[data-testid="stSidebar"] [data-testid="stCaptionContainer"] p {
    color: #bdc9e8 !important;
    font-size: 13px !important;
}

/* Homepage section headings */
.home-section-title {
    color: #172440;
    font-size: 25px;
    font-weight: 750;
    margin-top: 25px;
    margin-bottom: 8px;
}

.home-section-description {
    color: #586681;
    font-size: 15px;
    line-height: 1.7;
    margin-bottom: 22px;
}

/* Get started supporting text */
.home-support-text {
    padding-top: 10px;
    color: #53617c;
    font-size: 14px;
    font-weight: 500;
    line-height: 1.6;
}

/* Get Started button - specific styling */
div[data-testid="stButton"]:has(button[kind="secondary"]) button {
    background: linear-gradient(105deg, #4268e8, #7658e8) !important;
    color: #ffffff !important;
    border: none !important;
    border-radius: 10px !important;
    font-weight: 800 !important;
    font-size: 16px !important;
    min-height: 46px;
    box-shadow: 0 5px 14px rgba(66, 104, 232, 0.20);
}

div[data-testid="stButton"]:has(button[kind="secondary"]) button p,
div[data-testid="stButton"]:has(button[kind="secondary"]) button span {
    color: #ffffff !important;
    font-weight: 800 !important;
    font-size: 16px !important;
}

div[data-testid="stButton"]:has(button[kind="secondary"]) button:hover {
    filter: brightness(1.10);
    transform: translateY(-2px);
}

/* Step number */
.step-number {
    display: inline-block;
    color: #526ce0;
    background: #edf0ff;
    border-radius: 20px;
    padding: 6px 11px;
    font-size: 11px;
    font-weight: 750;
    letter-spacing: 1px;
    margin-bottom: 14px;
}

/* Footer */
.footer {
    margin-top: 45px;
    padding: 25px;
    text-align: center;
    color: #64718a;
    font-size: 13px;
    line-height: 1.8;
    border-top: 1px solid #dce3ef;
}

</style>
""", unsafe_allow_html=True)



# =====================================
# SIDEBAR NAVIGATION
# =====================================

with st.sidebar:

    st.markdown("## 🎯 Career Navigator")
    st.caption("Your career planning companion")

    st.divider()

    st.markdown("### Navigation")

    st.page_link("app.py", label="Home", icon="🏠")

    st.page_link(
        "pages/1_Career_Assessment.py",
        label="Career Assessment",
        icon="📝"
    )

    st.page_link(
        "pages/3_Career_Recommendations.py",
        label="Career Recommendations",
        icon="🎯"
    )

    st.page_link(
        "pages/7_Learning_Roadmap.py",
        label="Learning Roadmap",
        icon="🗺️"
    )

    st.page_link(
        "pages/8_Education_Explorer.py",
        label="Education Explorer",
        icon="🎓"
    )

    st.page_link(
        "pages/4_Career_Explorer.py",
        label="Career Explorer",
        icon="🔍"
    )

    st.page_link(
        "pages/2_Retrieve_Profile.py",
        label="Retrieve My Profile",
        icon="👤"
    )

    st.divider()

    st.markdown("### Your Journey")
    st.caption("Discover. Develop. Achieve.")


# =====================================
# HERO SECTION
# =====================================

st.html("""
<div class="hero">

    <span class="hero-tag">
        ✦ YOUR FUTURE STARTS WITH THE RIGHT DIRECTION
    </span>

    <h1>
        Discover Your Path.<br>
        <span>Build Your Future.</span>
    </h1>

    <p>
        Explore career opportunities, understand the skills you need,
        and create a personalized learning roadmap based on your
        interests, education and abilities.
    </p>

</div>
""")


# =====================================
# GET STARTED BUTTON
# =====================================

button_col, text_col = st.columns([1, 3])

with button_col:

    if st.button(
        "🚀 Get Started",
        use_container_width=True,
        key="home_get_started"
    ):
        st.switch_page("pages/1_Career_Assessment.py")

with text_col:

    st.markdown(
        """
        <div class="home-support-text">
            No login required · Start exploring your career options
        </div>
        """,
        unsafe_allow_html=True
    )


# =====================================
# FEATURES SECTION
# =====================================

st.markdown(
    """
    <div class="home-section-title">
        Explore Your Career Possibilities
    </div>

    <div class="home-section-description">
        Everything you need to make more informed career decisions.
    </div>
    """,
    unsafe_allow_html=True
)

col1, col2, col3 = st.columns(3, gap="medium")

with col1:

    st.html("""
    <div class="feature-card">

        <div class="feature-icon">🧭</div>

        <h3>Career Discovery</h3>

        <p>
            Explore career paths based on your interests,
            education and existing skills.
        </p>

    </div>
    """)

with col2:

    st.html("""
    <div class="feature-card">

        <div class="feature-icon">📊</div>

        <h3>Skill Gap Analysis</h3>

        <p>
            Understand which skills you already have
            and which skills you need to develop.
        </p>

    </div>
    """)

with col3:

    st.html("""
    <div class="feature-card">

        <div class="feature-icon">🗺️</div>

        <h3>Learning Roadmap</h3>

        <p>
            Follow a structured learning path with
            useful courses and practical projects.
        </p>

    </div>
    """)


# =====================================
# HOW IT WORKS SECTION
# =====================================

st.markdown(
    """
    <div class="home-section-title">
        How It Works
    </div>

    <div class="home-section-description">
        A simple process to help you plan your next steps.
    </div>
    """,
    unsafe_allow_html=True
)

step1, step2, step3 = st.columns(3, gap="medium")

with step1:

    st.html("""
    <div class="step-card">

        <div class="step-number">STEP 01</div>

        <h3>Share Your Profile</h3>

        <p>
            Enter your education, interests, skills
            and available study hours.
        </p>

    </div>
    """)

with step2:

    st.html("""
    <div class="step-card">

        <div class="step-number">STEP 02</div>

        <h3>Discover Careers</h3>

        <p>
            Explore career recommendations matched
            to your profile.
        </p>

    </div>
    """)

with step3:

    st.html("""
    <div class="step-card">

        <div class="step-number">STEP 03</div>

        <h3>Plan Your Journey</h3>

        <p>
            Explore the skills, education and projects
            needed for your chosen career.
        </p>

    </div>
    """)


# =====================================
# FOOTER
# =====================================

st.html("""
<div class="footer">

    AI Career Navigator · Explore. Learn. Grow.

    <br><br>

    Helping students make informed career decisions.

</div>
""")
