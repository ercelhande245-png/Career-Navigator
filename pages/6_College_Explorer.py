
import streamlit as st
import json
from pathlib import Path
import html


# =====================================
# PAGE CONFIGURATION
# =====================================

st.set_page_config(
    page_title="Degree & Course Explorer | Career Navigator",
    page_icon="🏫",
    layout="wide"
)


# =====================================
# PROJECT PATHS
# =====================================

BASE_DIR = Path(__file__).parent.parent
COLLEGES_FILE = BASE_DIR / "data" / "colleges.json"


# =====================================
# LOAD COLLEGE DATA
# =====================================

def load_colleges():
    try:
        with open(COLLEGES_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)

            if isinstance(data, list):
                return data

            st.error("The colleges.json file must contain a list of colleges.")
            return []

    except FileNotFoundError:
        st.error("The colleges.json file was not found.")
        return []

    except json.JSONDecodeError:
        st.error("There is an error in colleges.json. Please check its JSON format.")
        return []


colleges = load_colleges()


# =====================================
# SAFE TEXT
# =====================================

def safe_text(value):
    if value is None or value == "":
        return "Information not available."

    if isinstance(value, list):
        cleaned_values = [
            html.escape(str(item))
            for item in value
            if item is not None and str(item).strip()
        ]

        return ", ".join(cleaned_values) if cleaned_values else "Information not available."

    return html.escape(str(value))


# =====================================
# HELPER FUNCTION FOR SEARCH
# =====================================

def get_searchable_text(value):
    if value is None:
        return ""

    if isinstance(value, list):
        return " ".join(str(item) for item in value)

    return str(value)


# =====================================
# LOAD GLOBAL CSS
# =====================================

CSS_FILE = BASE_DIR / "assets" / "style.css"

if CSS_FILE.exists():
    with open(CSS_FILE, "r", encoding="utf-8") as file:
        st.markdown(
            f"<style>{file.read()}</style>",
            unsafe_allow_html=True
        )


# =====================================
# COLLEGE EXPLORER PAGE CSS
# =====================================

st.markdown("""
<style>

.st-key-college_hero {
    background: linear-gradient(115deg, #172d59 0%, #2854a6 55%, #6846a8 100%);
    border-radius: 20px;
    padding: 30px 35px;
    margin-bottom: 25px;
}

.st-key-college_hero h1 {
    color: #ffffff !important;
    font-size: 35px !important;
    font-weight: 800 !important;
    margin-bottom: 8px !important;
}

.st-key-college_hero p {
    color: #e8edff !important;
    font-size: 15px !important;
}

.hero-tag {
    display: inline-block;
    color: #ffffff;
    background: rgba(255,255,255,0.16);
    border: 1px solid rgba(255,255,255,0.25);
    border-radius: 20px;
    padding: 6px 13px;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 1px;
    margin-bottom: 12px;
}

[class*="st-key-college_card_"] {
    background: #ffffff !important;
    border: 1px solid #dce5f3 !important;
    border-radius: 17px !important;
    padding: 20px 22px !important;
    margin-bottom: 16px !important;
    box-shadow: 0 4px 14px rgba(32,58,105,0.045) !important;
    transition: 0.2s ease !important;
}

[class*="st-key-college_card_"]:hover {
    border-color: #9b79ed !important;
    box-shadow: 0 7px 22px rgba(104,70,168,0.15) !important;
}

.college-name {
    color: #172d59;
    font-size: 21px;
    font-weight: 800;
    margin-top: 12px;
    margin-bottom: 5px;
}

.college-location {
    color: #65748b;
    font-size: 13px;
    margin-bottom: 12px;
}

.college-type {
    display: inline-block;
    background: #f0eaff;
    color: #6846a8;
    border: 1px solid #dfd2ff;
    border-radius: 20px;
    padding: 5px 11px;
    font-size: 11px;
    font-weight: 800;
}

.college-section-title {
    color: #20375f;
    font-size: 14px;
    font-weight: 800;
    margin-top: 15px;
    margin-bottom: 5px;
}

.college-detail {
    color: #52627a;
    font-size: 13px;
    line-height: 1.6;
}

.college-note {
    background: #edf4ff;
    border-left: 4px solid #4778d0;
    border-radius: 8px;
    padding: 11px 14px;
    margin-top: 15px;
    margin-bottom: 17px;
    color: #294a7c;
    font-size: 12px;
    font-weight: 600;
}

[data-testid="stLinkButton"] {
    width: 100%;
}

[data-testid="stLinkButton"] a {
    width: 100%;
    min-height: 48px;
    display: flex;
    align-items: center;
    justify-content: center;
    background: linear-gradient(100deg,#2854a6,#6745a8) !important;
    border: none !important;
    border-radius: 10px !important;
    padding: 12px 16px !important;
    text-decoration: none !important;
    box-shadow: 0 4px 12px rgba(65,76,160,0.18) !important;
}

[data-testid="stLinkButton"] a p,
[data-testid="stLinkButton"] a span,
[data-testid="stLinkButton"] a {
    color: #ffffff !important;
    font-weight: 800 !important;
    font-size: 15px !important;
    opacity: 1 !important;
}

</style>
""", unsafe_allow_html=True)


# =====================================
# SIDEBAR
# =====================================

with st.sidebar:
    st.markdown("## 🎯 Career Navigator")
    st.caption("Your career planning companion")
    st.divider()

    st.markdown("### Navigation")
    st.page_link("app.py", label="Home", icon="🏠")
    st.page_link("pages/1_Career_Assessment.py", label="Career Assessment", icon="🎯")
    st.page_link("pages/2_Retrieve_Profile.py", label="Retrieve Profile", icon="🔎")
    st.page_link("pages/3_Career_Recommendations.py", label="Career Recommendations", icon="💡")
    st.page_link("pages/4_Career_Explorer.py", label="Career Explorer", icon="🧭")
    st.page_link("pages/5_Degree_Course_Explorer.py", label="Degree & Course Explorer", icon="🎓")
    st.page_link("pages/6_College_Explorer.py", label="College Explorer", icon="🏫")
    st.page_link("pages/7_Learning_Roadmap.py", label="Learning Roadmap", icon="🗺️")

    st.divider()
    st.caption("Your Journey • Your Future")


# =====================================
# HERO SECTION
# =====================================

with st.container(key="college_hero"):
    st.markdown(
        '<div class="hero-tag">EXPLORE HIGHER EDUCATION</div>',
        unsafe_allow_html=True
    )

    st.markdown("# College Explorer 🏫")

    st.markdown(
        "Discover universities and colleges across India. "
        "Explore institutions, understand admission information, "
        "and visit official websites for the latest details."
    )


st.write("")


# =====================================
# SEARCH AND FILTER SECTION
# =====================================

st.markdown("## Find Your College")

st.caption(
    "Search by college name, course, district, city, state, "
    "institution type or an alternative name."
)


# =====================================
# SEARCH INPUT
# =====================================

search_text = st.text_input(
    "Search colleges",
    placeholder="Enter college name, course, district, city or keyword...",
    key="college_search"
).strip().lower()


# =====================================
# STATE FILTER
# =====================================

all_states = sorted(set(
    str(college.get("state", "")).strip()
    for college in colleges
    if college.get("state")
))


filter_col1, filter_col2, filter_col3 = st.columns(3)


with filter_col1:

    selected_state = st.selectbox(
        "Select State / UT",
        ["All States / UTs"] + all_states,
        key="college_state_filter"
    )


# =====================================
# DISTRICT FILTER
# =====================================

available_districts = sorted(set(
    str(college.get("district", "")).strip()
    for college in colleges
    if college.get("district")
    and (
        selected_state == "All States / UTs"
        or college.get("state") == selected_state
    )
))


with filter_col2:

    selected_district = st.selectbox(
        "Select District",
        ["All Districts"] + available_districts,
        key="college_district_filter"
    )


# =====================================
# CITY FILTER
# =====================================

available_cities = sorted(set(
    str(college.get("city", "")).strip()
    for college in colleges
    if college.get("city")
    and (
        selected_state == "All States / UTs"
        or college.get("state") == selected_state
    )
    and (
        selected_district == "All Districts"
        or college.get("district") == selected_district
    )
))


with filter_col3:

    selected_city = st.selectbox(
        "Select City",
        ["All Cities"] + available_cities,
        key="college_city_filter"
    )


# =====================================
# FILTER COLLEGES
# =====================================

filtered_colleges = []

for college in colleges:

    aliases = college.get("aliases", [])

    searchable_values = [
        college.get("college_name", ""),
        college.get("city", ""),
        college.get("district", ""),
        college.get("state", ""),
        college.get("institution_type", ""),
        college.get("admission_information", ""),
        college.get("eligibility", ""),
        college.get("courses", []),
        aliases
    ]

    searchable_text = " ".join(
        get_searchable_text(value)
        for value in searchable_values
    ).lower()

    matches_search = (
        not search_text or search_text in searchable_text
    )

    matches_state = (
        selected_state == "All States / UTs"
        or college.get("state") == selected_state
    )

    matches_district = (
        selected_district == "All Districts"
        or college.get("district") == selected_district
    )

    matches_city = (
        selected_city == "All Cities"
        or college.get("city") == selected_city
    )

    if (
        matches_search
        and matches_state
        and matches_district
        and matches_city
    ):
        filtered_colleges.append(college)


# =====================================
# RESULTS
# =====================================

st.write("")

result_col1, result_col2 = st.columns([2, 1])

with result_col1:
    st.markdown("### Available Institutions")

with result_col2:
    st.markdown(
        f"<p style='text-align:right;color:#52627a;font-weight:700;'>"
        f"Showing {len(filtered_colleges)} of {len(colleges)} colleges"
        f"</p>",
        unsafe_allow_html=True
    )


st.info(
    "College details are provided as a starting directory. "
    "Courses, eligibility, fees and admission deadlines may change. "
    "Always confirm the latest information on the official college website."
)


# =====================================
# COLLEGE CARDS
# =====================================

if filtered_colleges:

    for index, college in enumerate(filtered_colleges):

        college_name = safe_text(college.get("college_name"))
        city = safe_text(college.get("city"))
        district = safe_text(college.get("district"))
        state = safe_text(college.get("state"))

        institution_type = safe_text(
            college.get("institution_type")
        )

        admission = safe_text(
            college.get("admission_information")
        )

        eligibility = safe_text(
            college.get("eligibility")
        )

        courses = college.get("courses", [])

        if courses:
            course_text = safe_text(courses)
        else:
            course_text = "Course list not yet verified."

        website = str(
            college.get("official_website", "")
        ).strip()

        # Build location without showing duplicate or missing values.
        location_parts = []

        for location in [
            college.get("city"),
            college.get("district"),
            college.get("state")
        ]:
            if location:
                location = str(location).strip()

                if location and location not in location_parts:
                    location_parts.append(location)

        location_text = safe_text(", ".join(location_parts))

        with st.container(
            border=True,
            key=f"college_card_{index}"
        ):

            st.markdown(
                f'<div class="college-type">{institution_type}</div>',
                unsafe_allow_html=True
            )

            st.markdown(
                f'<div class="college-name">{college_name}</div>',
                unsafe_allow_html=True
            )

            st.markdown(
                f'<div class="college-location">📍 {location_text}</div>',
                unsafe_allow_html=True
            )

            st.markdown(
                '<div class="college-section-title">Admission Information</div>',
                unsafe_allow_html=True
            )

            st.markdown(
                f'<div class="college-detail">{admission}</div>',
                unsafe_allow_html=True
            )

            st.markdown(
                '<div class="college-section-title">Eligibility</div>',
                unsafe_allow_html=True
            )

            st.markdown(
                f'<div class="college-detail">{eligibility}</div>',
                unsafe_allow_html=True
            )

            st.markdown(
                '<div class="college-section-title">Courses Offered</div>',
                unsafe_allow_html=True
            )

            st.markdown(
                f'<div class="college-detail">{course_text}</div>',
                unsafe_allow_html=True
            )

            st.markdown(
                '<div class="college-note">'
                'Check the official website for the latest course list, '
                'eligibility criteria, fees and admission deadlines.'
                '</div>',
                unsafe_allow_html=True
            )

            if website.startswith("https://") or website.startswith("http://"):

                st.link_button(
                    "🌐 Visit Official Website",
                    website,
                    key=f"college_website_{index}",
                    use_container_width=True
                )

            else:
                st.warning("Official website link is not available.")

else:

    st.warning(
        "No colleges found. Try another college name, state, district or city, "
        "or clear your search filters."
    )


# =====================================
# GUIDANCE SECTION
# =====================================

st.write("")
st.divider()

st.markdown("## Before Choosing a College")

st.caption(
    "A few important things to check before making an admission decision."
)


guide_col1, guide_col2, guide_col3 = st.columns(3)


with guide_col1:

    with st.container(border=True):

        st.markdown("### 🎓 Course & Curriculum")

        st.write(
            "Check whether the institution offers your preferred degree, "
            "specialisation and updated curriculum."
        )


with guide_col2:

    with st.container(border=True):

        st.markdown("### 📋 Admission & Eligibility")

        st.write(
            "Review entrance exams, minimum marks, eligibility rules, "
            "application dates and admission procedures."
        )


with guide_col3:

    with st.container(border=True):

        st.markdown("### 💰 Fees & Facilities")

        st.write(
            "Compare tuition fees, scholarships, accommodation, "
            "placements and available student facilities."
        )


# =====================================
# FOOTER
# =====================================

st.write("")

st.caption(
    "Career Navigator • Explore institutions and make informed decisions."
)
