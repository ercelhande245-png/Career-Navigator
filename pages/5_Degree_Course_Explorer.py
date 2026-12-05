
import streamlit as st
import json
import html
from pathlib import Path
from collections import defaultdict

# =====================================
# PAGE CONFIGURATION
# =====================================

st.set_page_config(
    page_title="Degree & Course Explorer |Career Navigator",
    page_icon="🎓",
    layout="wide"
)

# =====================================
# PROJECT PATHS
# =====================================

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "careers.json"
CSS_PATH = BASE_DIR / "assets" / "style.css"

# =====================================
# LOAD GLOBAL CSS
# =====================================

if CSS_PATH.exists():
    css = CSS_PATH.read_text(encoding="utf-8")
    st.markdown(
        f"<style>{css}</style>",
        unsafe_allow_html=True
    )

# =====================================
# PAGE DESIGN
# =====================================

st.markdown("""
<style>

/* PAGE BACKGROUND */

.stApp {
    background:
        radial-gradient(circle at 90% 5%,
        rgba(120, 105, 245, 0.08), transparent 30%),
        #eef2f9;
}

/* PAGE TITLE */

.main h1 {
    color: #17264a !important;
    font-size: 35px !important;
    font-weight: 800 !important;
}

/* HERO SECTION */

.st-key-degree_hero {
    background:
        radial-gradient(circle at 85% 15%,
        rgba(153, 137, 255, 0.35), transparent 32%),
        radial-gradient(circle at 10% 100%,
        rgba(56, 189, 248, 0.18), transparent 30%),
        linear-gradient(115deg, #17264c, #304b91 60%, #59449b);
    padding: 35px 38px;
    border-radius: 22px;
    border: 1px solid rgba(160, 174, 255, 0.35);
    box-shadow: 0 12px 30px rgba(35, 51, 105, 0.16);
    margin: 12px 0 22px 0;
}

.degree-hero-label {
    display: inline-block;
    background: rgba(255,255,255,0.13);
    border: 1px solid rgba(255,255,255,0.25);
    color: #e3e7ff !important;
    padding: 7px 13px;
    border-radius: 20px;
    font-size: 12px;
    font-weight: 750;
    letter-spacing: 1px;
}

.st-key-degree_hero h2 {
    color: #ffffff !important;
    font-size: 31px !important;
    font-weight: 800 !important;
    margin: 18px 0 10px 0;
}

.st-key-degree_hero p {
    color: #e5eaff !important;
    font-size: 16px;
    line-height: 1.75;
    max-width: 780px;
}

/* GENERAL TEXT */

.main h2, .main h3 {
    color: #20345e !important;
    font-weight: 750 !important;
}

.main h3 {
    border-left: 4px solid #7662e8;
    padding-left: 12px;
}

.main p, .main li {
    color: #35445f;
    line-height: 1.7;
}

/* INFORMATION NOTE */

div[data-testid="stAlert"] {
    border-radius: 12px;
}

/* SEARCH AREA */

.st-key-degree_search_area {
    background: linear-gradient(135deg, #ffffff, #f3f5ff);
    border: 1px solid #dce3f4;
    border-radius: 17px;
    padding: 20px 22px;
    box-shadow: 0 5px 16px rgba(42, 60, 105, 0.05);
    margin-bottom: 18px;
}

.stTextInput label,
.stSelectbox label {
    color: #293b60 !important;
    font-weight: 700 !important;
}

.stTextInput input,
.stSelectbox div[data-baseweb="select"] {
    background: #ffffff !important;
    color: #263653 !important;
    border-radius: 10px !important;
}

/* RESULT COUNT */

.result-count {
    display: inline-block;
    padding: 9px 15px;
    margin: 8px 0 18px 0;
    background: #e4eaff;
    border: 1px solid #cbd5ff;
    border-radius: 10px;
    color: #304b9b !important;
    font-weight: 750;
    font-size: 14px;
}

/* COURSE CARDS */

div[class*="st-key-course_card_"] {
    border-radius: 19px !important;
    border: 1px solid #d9e0f0 !important;
    padding: 20px 22px !important;
    margin-bottom: 22px;
    box-shadow: 0 7px 20px rgba(37, 54, 94, 0.07);
}

/* Different soft backgrounds */

div[class*="st-key-course_card_"]:nth-of-type(4n+1) {
    background: linear-gradient(135deg, #ffffff, #eef2ff) !important;
}

div[class*="st-key-course_card_"]:nth-of-type(4n+2) {
    background: linear-gradient(135deg, #ffffff, #eaf8ff) !important;
}

div[class*="st-key-course_card_"]:nth-of-type(4n+3) {
    background: linear-gradient(135deg, #ffffff, #f5efff) !important;
}

div[class*="st-key-course_card_"]:nth-of-type(4n+4) {
    background: linear-gradient(135deg, #ffffff, #eaf8f3) !important;
}

/* COURSE BADGES */

.course-badge {
    display: inline-block;
    background: #e6eaff;
    color: #4056ae !important;
    border: 1px solid #cdd6ff;
    border-radius: 20px;
    padding: 6px 12px;
    font-size: 12px;
    font-weight: 750;
    margin: 5px 5px 10px 0;
}

/* DURATION BOX */

.duration-box {
    background: linear-gradient(135deg, #e9f3ff, #f0edff);
    border: 1px solid #d4ddff;
    border-radius: 12px;
    padding: 13px 16px;
    margin: 10px 0 14px 0;
    color: #344879 !important;
}

.duration-heading {
    color: #344879 !important;
    font-size: 13px;
    font-weight: 800;
    margin-bottom: 7px;
}

/* EXPANDERS */

div[data-testid="stExpander"] {
    background: rgba(255,255,255,0.9) !important;
    border: 1px solid #d9e1f0 !important;
    border-radius: 13px !important;
    margin-top: 12px;
}

div[data-testid="stExpander"] summary {
    color: #304675 !important;
    font-weight: 750 !important;
}

div[data-testid="stExpander"] p,
div[data-testid="stExpander"] li {
    color: #35435c !important;
    line-height: 1.7;
}

/* RELATED CAREER ITEMS */

.related-career {
    background: #f0f3ff;
    border: 1px solid #dce2ff;
    border-radius: 10px;
    padding: 12px 14px;
    margin: 8px 0;
    color: #35436a !important;
}

.related-career-name {
    color: #354b98 !important;
    font-weight: 800;
    font-size: 14px;
}

.related-career-category {
    color: #596984 !important;
    font-size: 12px;
    margin-top: 4px;
}

/* GUIDANCE CARDS */

.guidance-card {
    box-sizing: border-box;
    height: 100%;
    min-height: 190px;
    padding: 22px;
    border-radius: 16px;
    border: 1px solid #dce3f2;
    box-shadow: 0 6px 18px rgba(37, 54, 94, 0.06);
}

.guidance-card h4 {
    color: #263c70 !important;
    font-size: 17px;
    font-weight: 800;
    margin: 0 0 12px 0;
}

.guidance-card p {
    color: #45536d !important;
    font-size: 14px;
    line-height: 1.75;
    margin: 0;
}

.guidance-one {
    background: linear-gradient(135deg, #ffffff, #eaf0ff);
}

.guidance-two {
    background: linear-gradient(135deg, #ffffff, #e9f8ff);
}

.guidance-three {
    background: linear-gradient(135deg, #ffffff, #f3edff);
}

/* FOOTER */

.footer-text {
    color: #52617d !important;
    font-size: 13px;
    text-align: center;
    padding: 10px;
}

/* RESPONSIVE */

@media (max-width: 700px) {

    .st-key-degree_hero {
        padding: 26px 20px;
    }

    .st-key-degree_hero h2 {
        font-size: 25px !important;
    }

    .main h1 {
        font-size: 29px !important;
    }

    div[class*="st-key-course_card_"] {
        padding: 15px !important;
    }

    .guidance-card {
        min-height: auto;
    }
}

</style>
""", unsafe_allow_html=True)


# =====================================
# HELPER FUNCTION
# =====================================

def safe_text(value):
    """Safely display text inside HTML."""
    return html.escape(str(value))


# =====================================
# LOAD CAREER DATA
# =====================================

@st.cache_data
def load_careers():
    with open(DATA_PATH, "r", encoding="utf-8") as file:
        data = json.load(file)

    if not isinstance(data, list):
        raise ValueError("Career data must be a JSON list.")

    return data


try:
    careers = load_careers()

except FileNotFoundError:
    st.error("Career dataset not found. Please check data/careers.json.")
    st.stop()

except json.JSONDecodeError:
    st.error("There is an error in careers.json. Please check its format.")
    st.stop()

except ValueError as error:
    st.error(str(error))
    st.stop()


# =====================================
# SIDEBAR NAVIGATION
# =====================================

with st.sidebar:

    st.markdown("## 🎯 Career Navigator")
    st.caption("Your career planning companion")
    st.divider()

    st.markdown("### Navigation")

    st.page_link("app.py", label="Home", icon="🏠")
    st.page_link("pages/1_Career_Assessment.py", label="Career Assessment", icon="📝")
    st.page_link("pages/2_Retrieve_Profile.py", label="Retrieve My Profile", icon="👤")
    st.page_link("pages/3_Career_Recommendations.py", label="Career Recommendations", icon="🎯")
    st.page_link("pages/4_Career_Explorer.py", label="Career Explorer", icon="🔍")
    st.page_link("pages/5_Degree_Course_Explorer.py", label="Degree & Course Explorer", icon="🎓")
    st.page_link("pages/6_College_Explorer.py", label="College Explorer", icon="🏫")
    st.page_link("pages/7_Learning_Roadmap.py", label="Learning Roadmap", icon="🗺️")

    st.divider()

    st.markdown("### Your Journey")
    st.caption("Discover. Develop. Achieve.")


# =====================================
# PAGE HEADER
# =====================================

st.title("🎓 Degree & Course Explorer")

with st.container(key="degree_hero"):

    st.markdown(
        '<span class="degree-hero-label">'
        'PLAN YOUR EDUCATIONAL JOURNEY</span>',
        unsafe_allow_html=True
    )

    st.markdown("## Find the Right Course for Your Career Goals")

    st.markdown(
        "Explore degrees and educational pathways connected to different "
        "careers. Understand typical programme durations and discover "
        "which career options may be related to each course."
    )

st.markdown(
    "Explore educational options without needing to complete a career assessment."
)

st.info(
    "Course durations are indicative. Actual duration, eligibility and "
    "admission requirements depend on the institution, programme and "
    "applicable admission rules."
)

st.divider()


# =====================================
# ORGANISE COURSE DATA
# =====================================

course_data = defaultdict(list)

for career in careers:

    education_paths = career.get("education_paths", [])
    durations = career.get("education_duration", {})

    for course in education_paths:

        duration = durations.get(
            course,
            "Duration varies by institution"
        )

        entry = {
            "career_name": career.get("career_name", "Unknown career"),
            "category": career.get("category", "Other"),
            "duration": duration,
            "career_id": career.get("career_id", "")
        }

        if entry not in course_data[course]:
            course_data[course].append(entry)


# =====================================
# SEARCH AND FILTER
# =====================================

st.subheader("🔎 Find an Educational Path")

with st.container(key="degree_search_area"):

    col1, col2 = st.columns([2, 1])

    with col1:

        search_query = st.text_input(
            "Search degrees or courses",
            placeholder="Try BSc, BTech, BCA, BCom..."
        )

    with col2:

        career_categories = sorted({
            career.get("category", "Other")
            for career in careers
        })

        selected_category = st.selectbox(
            "Career field",
            ["All Fields"] + career_categories
        )


# =====================================
# FILTER COURSE RESULTS
# =====================================

filtered_courses = []

query = search_query.strip().lower()

for course, related_careers in sorted(course_data.items()):

    matches_search = (
        query in course.lower()
        if query
        else True
    )

    if selected_category == "All Fields":

        matching_careers = related_careers

    else:

        matching_careers = [
            item for item in related_careers
            if item["category"] == selected_category
        ]

    if matches_search and matching_careers:

        filtered_courses.append(
            (course, matching_careers)
        )


st.markdown(
    f'<div class="result-count">'
    f'Showing {len(filtered_courses)} educational paths'
    f'</div>',
    unsafe_allow_html=True
)


# =====================================
# DISPLAY COURSE CARDS
# =====================================

if not filtered_courses:

    st.warning(
        "No matching educational paths found. "
        "Try another search term or career field."
    )

else:

    for index, (course, related_careers) in enumerate(filtered_courses):

        with st.container(
            border=True,
            key=f"course_card_{index}"
        ):

            st.markdown(
                f"### 🎓 {safe_text(course)}"
            )

            st.markdown(
                f'<span class="course-badge">'
                f'{len(related_careers)} related career option(s)'
                f'</span>',
                unsafe_allow_html=True
            )

            durations = sorted({
                item["duration"]
                for item in related_careers
            })

            st.markdown(
                '<div class="duration-heading">'
                '⏳ Typical Programme Duration</div>',
                unsafe_allow_html=True
            )

            for duration in durations:

                st.markdown(
                    f'<div class="duration-box">'
                    f'{safe_text(duration)}'
                    f'</div>',
                    unsafe_allow_html=True
                )

            # RELATED CAREERS

            with st.expander("Explore Related Careers  ↓"):

                st.markdown(
                    "**Career options connected to this educational path**"
                )

                for item in related_careers:

                    st.markdown(
                        f"""
                        <div class="related-career">
                            <div class="related-career-name">
                                {safe_text(item["career_name"])}
                            </div>
                            <div class="related-career-category">
                                Field: {safe_text(item["category"])}
                            </div>
                        </div>
                        """,
                        unsafe_allow_html=True
                    )

                    st.caption(
                        f"Duration listed for this career: {item['duration']}"
                    )


# =====================================
# ADDITIONAL GUIDANCE
# =====================================

st.divider()

st.subheader("💡 Before Choosing a Course")

st.markdown(
    "Consider these three factors before deciding on an educational pathway."
)

guidance_col1, guidance_col2, guidance_col3 = st.columns(3)

with guidance_col1:

    st.markdown(
        """
        <div class="guidance-card guidance-one">
            <h4>📋 Eligibility</h4>
            <p>
                Check the admission requirements, subject combinations,
                entrance examinations and eligibility criteria for the
                programme you are considering.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

with guidance_col2:

    st.markdown(
        """
        <div class="guidance-card guidance-two">
            <h4>🏫 Institution</h4>
            <p>
                Compare recognised institutions, their curriculum,
                facilities, accreditation and admission procedures.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

with guidance_col3:

    st.markdown(
        """
        <div class="guidance-card guidance-three">
            <h4>🎯 Career Goals</h4>
            <p>
                Consider whether the course develops the knowledge
                and skills relevant to your intended career.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )


# =====================================
# FOOTER
# =====================================

st.divider()

st.markdown(
    """
    <div class="footer-text">
        🎯 Career Navigator |
        Explore educational paths and plan your future.
    </div>
    """,
    unsafe_allow_html=True
)
