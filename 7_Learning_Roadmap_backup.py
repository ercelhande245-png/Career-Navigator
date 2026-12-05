
import streamlit as st
import json
import html
from pathlib import Path

from modules.database import get_profile


# =====================================
# PAGE CONFIGURATION
# =====================================

st.set_page_config(
    page_title="Learning Roadmap | AI Career Navigator",
    page_icon="🗺️",
    layout="wide"
)

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "data" / "careers.json"
PROJECTS_PATH = BASE_DIR / "data" / "roadmap_projects.json"
CSS_PATH = BASE_DIR / "assets" / "style.css"


# =====================================
# LOAD GLOBAL CSS
# =====================================

if CSS_PATH.exists():
    css = CSS_PATH.read_text(encoding="utf-8")
    st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)


# =====================================
# ROADMAP PAGE DESIGN
# =====================================

st.markdown("""
<style>

/* MAIN HERO */

.st-key-roadmap_hero {
    background: linear-gradient(115deg, #172d59 0%, #2854a6 55%, #6846a8 100%);
    border-radius: 20px;
    padding: 30px 35px;
    margin-bottom: 25px;
    box-shadow: 0 7px 22px rgba(35, 60, 115, 0.12);
}

.st-key-roadmap_hero h1 {
    color: #ffffff !important;
    font-size: 34px !important;
    font-weight: 800 !important;
    margin-bottom: 10px !important;
}

.st-key-roadmap_hero p {
    color: #e8edff !important;
    font-size: 15px !important;
    line-height: 1.7 !important;
}

.roadmap-tag {
    display: inline-block;
    background: rgba(255,255,255,0.16);
    border: 1px solid rgba(255,255,255,0.25);
    border-radius: 20px;
    padding: 6px 13px;
    color: #ffffff;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 1px;
    margin-bottom: 12px;
}


/* SECTION HEADINGS */

.roadmap-section-heading {
    color: #172d59;
    font-size: 23px;
    font-weight: 800;
    margin-top: 12px;
    margin-bottom: 5px;
}

.roadmap-section-caption {
    color: #64748b;
    font-size: 13px;
    margin-bottom: 17px;
}


/* PROFILE CARDS */

.st-key-roadmap_profile_card,
.st-key-roadmap_profile_summary_card {
    background: #ffffff !important;
    border: 1px solid #dce5f3 !important;
    border-radius: 17px !important;
    padding: 21px 24px !important;
    box-shadow: 0 4px 14px rgba(32,58,105,0.05) !important;
}

.st-key-roadmap_profile_summary_card {
    transition: 0.2s ease !important;
}

.st-key-roadmap_profile_summary_card:hover {
    border-color: #a58ae5 !important;
    box-shadow: 0 7px 20px rgba(104,70,168,0.12) !important;
}

.profile-label {
    color: #64748b;
    font-size: 12px;
    font-weight: 700;
    margin-bottom: 4px;
}

.profile-value {
    color: #172d59;
    font-size: 15px;
    font-weight: 750;
    margin-bottom: 15px;
}


/* CAREER SELECTION */

.st-key-roadmap_career_card {
    background: #ffffff !important;
    border: 1px solid #dce5f3 !important;
    border-radius: 17px !important;
    padding: 21px 24px !important;
    box-shadow: 0 4px 14px rgba(32,58,105,0.05) !important;
}


/* GENERAL CARD DESIGN */

[class*="st-key-phase_card_"],
[class*="st-key-skill_card_"],
[class*="st-key-weekly_card_"],
[class*="st-key-project_card_"],
.st-key-career_overview_card,
.st-key-certification_card,
.st-key-preparation_card,
.st-key-skill_list_card_have,
.st-key-skill_list_card_develop {
    background: #ffffff !important;
    border: 1px solid #dce5f3 !important;
    border-radius: 17px !important;
    padding: 20px 22px !important;
    margin-bottom: 13px !important;
    box-shadow: 0 4px 14px rgba(32,58,105,0.045) !important;
    transition: 0.2s ease !important;
}

[class*="st-key-phase_card_"]:hover,
[class*="st-key-skill_card_"]:hover,
[class*="st-key-weekly_card_"]:hover,
[class*="st-key-project_card_"]:hover,
.st-key-career_overview_card:hover,
.st-key-certification_card:hover,
.st-key-preparation_card:hover,
.st-key-skill_list_card_have:hover,
.st-key-skill_list_card_develop:hover {
    border-color: #a58ae5 !important;
    box-shadow: 0 7px 20px rgba(104,70,168,0.12) !important;
}


/* PHASE LABEL */

.phase-label {
    display: inline-block;
    background: #f0eaff;
    color: #6846a8;
    border: 1px solid #dfd2ff;
    border-radius: 20px;
    padding: 5px 12px;
    font-size: 11px;
    font-weight: 800;
    margin-bottom: 10px;
}

.phase-title {
    color: #172d59;
    font-size: 18px;
    font-weight: 800;
    margin-bottom: 7px;
}

.phase-description {
    color: #52627a;
    font-size: 13px;
    line-height: 1.6;
}

.phase-topic {
    color: #334155;
    font-size: 14px;
    line-height: 1.8;
    padding-left: 4px;
    margin-bottom: 4px;
    text-align: left;
}


/* SKILL METRIC CARDS */

.st-key-skill_card_0 {
    border-top: 4px solid #4778d0 !important;
}

.st-key-skill_card_1 {
    border-top: 4px solid #169b83 !important;
}

.st-key-skill_card_2 {
    border-top: 4px solid #9a68d0 !important;
}


/* SKILL LIST CARDS */

.skill-card-heading {
    color: #20375f;
    font-size: 16px;
    font-weight: 800;
    margin-bottom: 12px;
}


/* WEEKLY CARDS */

.st-key-weekly_card_0 {
    border-top: 4px solid #4778d0 !important;
}

.st-key-weekly_card_1 {
    border-top: 4px solid #169b83 !important;
}

.st-key-weekly_card_2 {
    border-top: 4px solid #9a68d0 !important;
}


/* PROJECT CARDS */

.st-key-project_card_beginner {
    border-top: 4px solid #169b83 !important;
}

.st-key-project_card_intermediate {
    border-top: 4px solid #d49a30 !important;
}

.st-key-project_card_advanced {
    border-top: 4px solid #4778d0 !important;
}


/* CERTIFICATION AND GUIDANCE */

.st-key-certification_card {
    border-left: 5px solid #6846a8 !important;
}

.st-key-preparation_card {
    border-left: 5px solid #169b83 !important;
}


/* BUTTONS */

.st-key-roadmap_profile_card [data-testid="stBaseButton-primary"],
.st-key-roadmap_career_card [data-testid="stBaseButton-primary"] {
    background: linear-gradient(100deg,#2854a6,#6745a8) !important;
    color: #ffffff !important;
    border: none !important;
    border-radius: 10px !important;
    font-weight: 800 !important;
    min-height: 45px !important;
    box-shadow: 0 4px 12px rgba(65,76,160,0.18) !important;
}

.st-key-roadmap_profile_card [data-testid="stBaseButton-primary"] p,
.st-key-roadmap_career_card [data-testid="stBaseButton-primary"] p {
    color: #ffffff !important;
    font-weight: 800 !important;
}

[data-testid="stBaseButton-primary"] {
    background: linear-gradient(100deg,#2854a6,#6745a8) !important;
    color: #ffffff !important;
    border: none !important;
    border-radius: 10px !important;
    font-weight: 800 !important;
}

[data-testid="stBaseButton-primary"] p {
    color: #ffffff !important;
    font-weight: 800 !important;
}


/* METRICS */

[data-testid="stMetric"] {
    background: #f5f7ff;
    border: 1px solid #e1e7f5;
    border-radius: 12px;
    padding: 13px 15px;
}


/* GENERAL TEXT */

.st-key-roadmap_profile_card p,
.st-key-roadmap_profile_summary_card p,
.st-key-roadmap_career_card p,
[class*="st-key-phase_card_"] p,
[class*="st-key-weekly_card_"] p,
[class*="st-key-project_card_"] p,
.st-key-certification_card p,
.st-key-preparation_card p,
.st-key-skill_list_card_have p,
.st-key-skill_list_card_develop p {
    line-height: 1.65;
}

</style>
""", unsafe_allow_html=True)


# =====================================
# LOAD DATA
# =====================================

@st.cache_data
def load_careers():
    with open(DATA_PATH, "r", encoding="utf-8") as file:
        return json.load(file)


@st.cache_data
def load_roadmap_projects():
    with open(PROJECTS_PATH, "r", encoding="utf-8") as file:
        return json.load(file)


try:
    careers = load_careers()

    if not isinstance(careers, list):
        st.error("The careers.json file must contain a list of careers.")
        st.stop()

except FileNotFoundError:
    st.error("Career dataset not found. Check data/careers.json.")
    st.stop()
except json.JSONDecodeError:
    st.error("There is an error in careers.json. Check its JSON format.")
    st.stop()


try:
    roadmap_projects = load_roadmap_projects()

    if not isinstance(roadmap_projects, dict):
        st.error("The roadmap_projects.json file must contain a JSON object.")
        st.stop()

except FileNotFoundError:
    st.error("Project dataset not found. Check data/roadmap_projects.json.")
    st.stop()
except json.JSONDecodeError:
    st.error("There is an error in data/roadmap_projects.json.")
    st.stop()


# =====================================
# HELPER FUNCTIONS
# =====================================

def convert_to_list(value):
    """Convert a list or comma-separated string into a clean list of strings."""

    if isinstance(value, list):
        return [
            str(item).strip()
            for item in value
            if item is not None and str(item).strip()
        ]

    if isinstance(value, str):
        return [
            item.strip()
            for item in value.split(",")
            if item.strip()
        ]

    return []


def build_fallback_phases(career_name, required_skills):
    """
    Build a five-phase general roadmap for careers
    that do not have a separately written roadmap.
    """

    skills = convert_to_list(required_skills)

    # Divide all required skills into three groups.
    skill_groups = [
        skills[index::3]
        for index in range(3)
    ]

    return [
        (
            "Understand the Career Foundations",
            f"Learn about the role of a {career_name}, its responsibilities "
            "and the basic concepts used in this field.",
            [
                "Career overview and responsibilities",
                "Core concepts and terminology",
                "Industry applications"
            ]
        ),
        (
            "Develop Essential Skills",
            "Build the subject knowledge and essential skills required "
            "to understand this career.",
            skill_groups[0] or [
                "Fundamental subject knowledge",
                "Problem solving"
            ]
        ),
        (
            "Learn Tools and Technical Skills",
            "Explore the tools, technologies and methods that may be "
            "used in this professional field.",
            skill_groups[1] or [
                "Relevant software and tools",
                "Professional methods"
            ]
        ),
        (
            "Apply Your Knowledge",
            "Practise what you have learned through assignments, "
            "case studies and practical activities.",
            skill_groups[2] + [
                "Practical exercises",
                "Case studies"
            ]
        ),
        (
            "Build a Portfolio and Prepare for Careers",
            "Demonstrate your knowledge and prepare for further study "
            "or future employment opportunities.",
            [
                "Portfolio development",
                "Project documentation",
                "Communication skills",
                "Interview preparation"
            ]
        )
    ]


def build_fallback_projects(career_name, required_skills):
    """
    Create general project suggestions when a career
    does not have project entries in roadmap_projects.json.
    """

    skills = convert_to_list(required_skills)

    skill_one = skills[0] if len(skills) > 0 else "core concepts"
    skill_two = skills[1] if len(skills) > 1 else "problem solving"
    skill_three = skills[2] if len(skills) > 2 else "practical knowledge"

    return {
        "beginner": [
            f"Prepare a beginner-friendly learning report about {career_name}.",
            f"Create a concept chart explaining {skill_one}.",
            f"Complete basic exercises related to {skill_two}."
        ],
        "intermediate": [
            f"Complete a practical assignment using {skill_one}.",
            f"Prepare a case study related to {career_name}.",
            f"Create a small project combining {skill_one} and {skill_two}."
        ],
        "advanced": [
            f"Develop a complete project demonstrating knowledge of {career_name}.",
            f"Solve a detailed case study using {skill_two} and {skill_three}.",
            f"Prepare a documented portfolio project related to {career_name}."
        ]
    }


# =====================================
# CAREER LEARNING PHASES
# =====================================

roadmap_phases = {
    "Cybersecurity Analyst": [
        ("Build Computer Science Foundations", "Understand how computers and operating systems work.", ["Computer fundamentals", "Operating systems", "Command-line basics"]),
        ("Learn Networking Fundamentals", "Understand how devices communicate and exchange information.", ["Computer networks", "IP addresses", "Network protocols", "Basic networking"]),
        ("Understand Cybersecurity", "Learn the principles of protecting systems and information.", ["Security fundamentals", "Common cyber threats", "Authentication", "Risk awareness"]),
        ("Explore Defensive Security Tools", "Learn how security professionals monitor and protect systems.", ["Security monitoring", "Log analysis", "Firewalls", "Incident awareness"]),
        ("Build Projects and Prepare for Careers", "Apply your knowledge through safe, authorised practice projects.", ["Security documentation", "Defensive analysis", "Portfolio development", "Interview preparation"])
    ],
    "Software Developer": [
        ("Programming Foundations", "Develop logical thinking and programming basics.", ["Programming fundamentals", "Python or Java", "Problem solving"]),
        ("Data Structures and Algorithms", "Learn how to organise and process information.", ["Arrays and lists", "Searching and sorting", "Data structures"]),
        ("Application Development", "Learn to create useful software applications.", ["Object-oriented programming", "Databases", "APIs"]),
        ("Development Tools and Testing", "Understand professional development workflows.", ["Git and GitHub", "Debugging", "Software testing"]),
        ("Projects and Career Preparation", "Build a portfolio of working applications.", ["Portfolio projects", "Documentation", "Interview preparation"])
    ],
    "Data Analyst": [
        ("Data and Statistics Foundations", "Understand data and how it is interpreted.", ["Statistics", "Data types", "Basic mathematics"]),
        ("Spreadsheet and SQL Skills", "Learn to organise and retrieve data.", ["Microsoft Excel", "SQL", "Data cleaning"]),
        ("Python for Data Analysis", "Learn to analyse datasets using programming.", ["Python", "Pandas", "NumPy"]),
        ("Visualisation and Insights", "Turn data into meaningful findings.", ["Power BI or Tableau", "Data visualisation", "Reporting"]),
        ("Projects and Career Preparation", "Create an analytical portfolio.", ["Real-world datasets", "Case studies", "Portfolio development"])
    ],
    "Machine Learning Engineer": [
        ("Mathematics and Programming Foundations", "Build the foundations required for machine learning.", ["Python", "Mathematics", "Statistics"]),
        ("Data Handling and Analysis", "Learn to prepare and understand datasets.", ["NumPy", "Pandas", "Data preprocessing"]),
        ("Machine Learning Fundamentals", "Understand how machine learning models work.", ["Supervised learning", "Unsupervised learning", "Model evaluation"]),
        ("Model Development and Deployment", "Build and evaluate machine learning applications.", ["Model training", "Model testing", "Deployment basics"]),
        ("Projects and Career Preparation", "Develop practical machine learning projects.", ["Portfolio projects", "Model documentation", "Interview preparation"])
    ],
    "UI/UX Designer": [
        ("Design Foundations", "Understand visual design and user-centred thinking.", ["Design principles", "Colour and typography", "Visual hierarchy"]),
        ("Understand Users", "Learn how to identify user needs.", ["User research", "Personas", "User journeys"]),
        ("Wireframing and Prototyping", "Plan and demonstrate interface ideas.", ["Wireframes", "Prototyping", "Figma"]),
        ("Interface Design and Testing", "Improve designs through feedback.", ["UI design", "Usability testing", "Accessibility"]),
        ("Portfolio and Career Preparation", "Present your design work professionally.", ["Case studies", "Design portfolio", "Presentation skills"])
    ],
    "Digital Marketing Specialist": [
        ("Marketing Foundations", "Understand audiences and marketing principles.", ["Marketing fundamentals", "Audience research", "Brand awareness"]),
        ("Content and Social Media", "Learn to create and manage digital content.", ["Content strategy", "Social media", "Copywriting"]),
        ("Search and Advertising", "Understand how online campaigns reach audiences.", ["SEO", "Search advertising", "Campaign planning"]),
        ("Analytics and Optimisation", "Measure and improve campaign performance.", ["Google Analytics", "Performance metrics", "Reporting"]),
        ("Campaign Projects and Career Preparation", "Build a portfolio of marketing work.", ["Campaign planning", "Marketing case studies", "Portfolio development"])
    ],
    "Business Analyst": [
        ("Business Foundations", "Understand how organisations and processes work.", ["Business fundamentals", "Problem solving", "Critical thinking"]),
        ("Data and Analytical Skills", "Learn to interpret business information.", ["Excel", "SQL basics", "Data analysis"]),
        ("Requirements and Documentation", "Learn to identify and record business needs.", ["Requirement gathering", "Documentation", "Process mapping"]),
        ("Tools and Communication", "Develop practical business analysis skills.", ["Visualisation tools", "Presentation", "Stakeholder communication"]),
        ("Case Studies and Career Preparation", "Apply your skills to business problems.", ["Business case studies", "Portfolio", "Interview preparation"])
    ],
    "Financial Analyst": [
        ("Finance Foundations", "Understand financial concepts and terminology.", ["Accounting basics", "Financial concepts", "Mathematics"]),
        ("Spreadsheet Skills", "Learn to organise and analyse financial information.", ["Excel", "Formulas", "Financial data"]),
        ("Financial Analysis", "Understand how to interpret financial performance.", ["Financial statements", "Ratio analysis", "Budgeting"]),
        ("Modelling and Reporting", "Develop structured financial analysis skills.", ["Financial modelling", "Forecasting", "Reporting"]),
        ("Projects and Career Preparation", "Apply financial knowledge to case studies.", ["Financial case studies", "Portfolio", "Interview preparation"])
    ],
    "Civil Engineer": [
        ("Engineering Foundations", "Understand the basic principles of civil engineering.", ["Mathematics", "Physics", "Engineering drawing"]),
        ("Construction Materials and Methods", "Learn about materials and construction processes.", ["Concrete", "Steel", "Construction methods"]),
        ("Structural and Design Fundamentals", "Understand basic design concepts.", ["Structural concepts", "Surveying", "Technical drawings"]),
        ("Engineering Tools and Practical Work", "Develop practical technical skills.", ["CAD tools", "Project planning", "Site practices"]),
        ("Projects and Career Preparation", "Apply engineering concepts to projects.", ["Design projects", "Technical documentation", "Practical experience"])
    ],
    "Teacher": [
        ("Subject Knowledge Foundations", "Strengthen knowledge of the subject you want to teach.", ["Subject knowledge", "Concept clarity", "Communication"]),
        ("Understanding Learners", "Learn how students understand and learn.", ["Learning styles", "Student development", "Inclusive learning"]),
        ("Teaching Methods", "Explore ways to explain concepts effectively.", ["Lesson planning", "Teaching strategies", "Classroom activities"]),
        ("Assessment and Classroom Practice", "Learn to evaluate student learning.", ["Assessment methods", "Feedback", "Classroom management"]),
        ("Teaching Portfolio and Career Preparation", "Prepare teaching materials and practical experience.", ["Sample lesson plans", "Teaching demonstrations", "Portfolio"])
    ]
}


# =====================================
# SIDEBAR NAVIGATION
# =====================================

with st.sidebar:
    st.markdown("## 🎯 AI Navigator")
    st.caption("Your career planning companion")
    st.divider()

    st.markdown("### Navigation")

    st.page_link("app.py", label="Home", icon="🏠")
    st.page_link("pages/1_Career_Assessment.py", label="Career Assessment", icon="📝")
    st.page_link("pages/2_Retrieve_Profile.py", label="Retrieve My Profile", icon="👤")
    st.page_link("pages/4_Career_Explorer.py", label="Career Explorer", icon="🔍")
    st.page_link("pages/5_Degree_Course_Explorer.py", label="Degree & Course Explorer", icon="🎓")
    st.page_link("pages/6_College_Explorer.py", label="College Explorer", icon="🏫")
    st.page_link("pages/7_Learning_Roadmap.py", label="Learning Roadmap", icon="🗺️")

    st.divider()
    st.markdown("### Your Journey")
    st.caption("Discover. Develop. Achieve.")
    st.page_link("pages/3_Career_Recommendations.py", label="Career Recommendations", icon="🎯")


# =====================================
# HERO SECTION
# =====================================

with st.container(key="roadmap_hero"):
    st.markdown(
        '<div class="roadmap-tag">YOUR PERSONAL LEARNING JOURNEY</div>',
        unsafe_allow_html=True
    )
    st.markdown("# Personalised Learning Roadmap 🗺️")
    st.markdown(
        "Turn your career goal into a structured learning journey. "
        "Explore the skills, learning phases and practical projects "
        "that can help you prepare step by step."
    )


# =====================================
# PROFILE SELECTION
# =====================================

st.markdown(
    '<div class="roadmap-section-heading">Your Student Profile</div>',
    unsafe_allow_html=True
)
st.markdown(
    '<div class="roadmap-section-caption">Load your saved profile to build a learning plan around your current skills and study time.</div>',
    unsafe_allow_html=True
)

session_profile = st.session_state.get("student_profile")

if session_profile and session_profile.get("profile_id"):
    active_profile = session_profile
else:
    with st.container(border=True, key="roadmap_profile_card"):

        profile_id = st.text_input(
            "Enter your Profile ID",
            placeholder="Example: ACN-XXXXXXXX"
        )

        if st.button("Load My Profile", type="primary", use_container_width=True):
            if not profile_id.strip():
                st.warning("Please enter your Profile ID.")
            else:
                loaded_profile = get_profile(profile_id.strip().upper())

                if loaded_profile:
                    st.session_state["roadmap_profile"] = loaded_profile
                    st.success("Student profile loaded successfully.")
                else:
                    st.error("Profile not found. Check your Profile ID.")

    active_profile = st.session_state.get("roadmap_profile")

if not active_profile:
    st.info("Load a saved student profile to continue.")
    st.stop()


# =====================================
# PROFILE INFORMATION
# =====================================

student_skills = convert_to_list(active_profile.get("skills", []))

student_name = html.escape(str(active_profile.get("name") or "Not provided"))
profile_id_display = html.escape(str(active_profile.get("profile_id", "Not available")))
education_level = html.escape(str(active_profile.get("education_level", "Not provided")))
qualification = html.escape(str(active_profile.get("degree_or_stream", "Not provided")))
study_time_display = html.escape(str(active_profile.get("study_hours", "Not provided")))
skills_display = html.escape(", ".join(student_skills) if student_skills else "None listed")

with st.container(border=True, key="roadmap_profile_summary_card"):

    st.markdown("### Your Profile Overview")
    st.caption("Your saved academic and learning information")

    profile_col1, profile_col2 = st.columns(2)

    with profile_col1:
        st.markdown(f'<div class="profile-label">STUDENT NAME</div><div class="profile-value">{student_name}</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="profile-label">PROFILE ID</div><div class="profile-value">{profile_id_display}</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="profile-label">EDUCATION LEVEL</div><div class="profile-value">{education_level}</div>', unsafe_allow_html=True)

    with profile_col2:
        st.markdown(f'<div class="profile-label">CURRENT QUALIFICATION</div><div class="profile-value">{qualification}</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="profile-label">WEEKLY STUDY TIME</div><div class="profile-value">{study_time_display}</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="profile-label">EXISTING SKILLS</div><div class="profile-value">{skills_display}</div>', unsafe_allow_html=True)


# =====================================
# CAREER SELECTION
# =====================================

st.write("")

st.markdown(
    '<div class="roadmap-section-heading">Choose Your Target Career</div>',
    unsafe_allow_html=True
)
st.markdown(
    '<div class="roadmap-section-caption">Select the career you want to prepare for and generate your learning roadmap.</div>',
    unsafe_allow_html=True
)

career_names = sorted([
    str(career["career_name"]).strip()
    for career in careers
    if isinstance(career, dict)
    and career.get("career_name")
])

if not career_names:
    st.error("No valid careers were found in careers.json.")
    st.stop()

with st.container(border=True, key="roadmap_career_card"):

    selected_career_name = st.selectbox(
        "Which career do you want to prepare for?",
        career_names,
        key="roadmap_career_selector"
    )

    if st.button("Generate My Learning Roadmap", type="primary", use_container_width=True):
        st.session_state["generated_roadmap_career"] = selected_career_name


# =====================================
# GENERATE ROADMAP
# =====================================

generated_career_name = st.session_state.get("generated_roadmap_career")

if generated_career_name:

    selected_career = next(
        (
            career for career in careers
            if isinstance(career, dict)
            and career.get("career_name") == generated_career_name
        ),
        None
    )

    if selected_career is None:
        st.warning("The previously selected career is no longer available. Please select it again.")
        st.session_state.pop("generated_roadmap_career", None)
        st.stop()

    selected_career_name = generated_career_name

    # Normalise required skills to avoid errors if the JSON
    # contains a string instead of a list.
    required_skills = convert_to_list(
        selected_career.get("required_skills", [])
    )

    existing_skill_names = {
        skill.strip().casefold()
        for skill in student_skills
    }

    matched_skills = [
        skill for skill in required_skills
        if skill.casefold() in existing_skill_names
    ]

    missing_skills = [
        skill for skill in required_skills
        if skill.casefold() not in existing_skill_names
    ]


    # =====================================
    # SELECTED CAREER OVERVIEW
    # =====================================

    st.write("")
    st.markdown(
        '<div class="roadmap-section-heading">Your Selected Career</div>',
        unsafe_allow_html=True
    )

    with st.container(border=True, key="career_overview_card"):

        st.markdown(f"### 🎯 {selected_career_name}")

        st.write(
            selected_career.get(
                "description",
                "Explore this career and its required skills."
            )
        )

        st.caption("Your roadmap below is based on this selected career.")


    # =====================================
    # SKILL ANALYSIS
    # =====================================

    st.write("")
    st.markdown(
        '<div class="roadmap-section-heading">Your Career Skill Analysis</div>',
        unsafe_allow_html=True
    )
    st.markdown(
        '<div class="roadmap-section-caption">Compare the skills listed in your profile with the skills required for this career.</div>',
        unsafe_allow_html=True
    )

    skill_col1, skill_col2, skill_col3 = st.columns(3)

    skill_metrics = [
        ("Required Skills", len(required_skills)),
        ("Skills You Have", len(matched_skills)),
        ("Skills to Develop", len(missing_skills))
    ]

    for index, (column, metric) in enumerate(zip(
        [skill_col1, skill_col2, skill_col3],
        skill_metrics
    )):
        with column:
            with st.container(border=True, key=f"skill_card_{index}"):
                st.metric(metric[0], metric[1])

    skill_left, skill_right = st.columns(2)

    with skill_left:
        with st.container(border=True, key="skill_list_card_have"):
            st.markdown(
                '<div class="skill-card-heading">✓ Skills You Already Have</div>',
                unsafe_allow_html=True
            )

            if matched_skills:
                for skill in matched_skills:
                    st.markdown(f"🟢 {skill}")
            else:
                st.write("No direct skill matches found.")

    with skill_right:
        with st.container(border=True, key="skill_list_card_develop"):
            st.markdown(
                '<div class="skill-card-heading">Skills to Develop</div>',
                unsafe_allow_html=True
            )

            if missing_skills:
                for skill in missing_skills:
                    st.markdown(f"🔹 {skill}")
            else:
                st.write("All listed skills match your profile.")

    st.caption(
        "Skill matches are based on the names recorded in your profile. "
        "They do not measure your actual proficiency."
    )


    # =====================================
    # FIVE-PHASE LEARNING ROADMAP
    # =====================================

    st.write("")
    st.markdown(
        '<div class="roadmap-section-heading">Your Five-Phase Learning Roadmap</div>',
        unsafe_allow_html=True
    )
    st.markdown(
        '<div class="roadmap-section-caption">Follow these suggested learning stages in order. Adjust the pace according to your progress.</div>',
        unsafe_allow_html=True
    )

    # Use the original custom roadmap when available.
    # Otherwise, build a five-phase fallback roadmap.
    phases = roadmap_phases.get(selected_career_name)

    if not phases:
        phases = build_fallback_phases(
            selected_career_name,
            required_skills
        )

    for index, phase in enumerate(phases, start=1):

        phase_name, phase_description, focus_areas = phase

        with st.container(border=True, key=f"phase_card_{index}"):

            st.markdown(
                f'<div class="phase-label">PHASE {index} OF 5</div>',
                unsafe_allow_html=True
            )

            st.markdown(
                f'<div class="phase-title">{html.escape(phase_name)}</div>',
                unsafe_allow_html=True
            )

            st.markdown(
                f'<div class="phase-description">{html.escape(phase_description)}</div>',
                unsafe_allow_html=True
            )

            st.write("")
            st.markdown("**Topics and skills to cover**")

            for topic in focus_areas:
                st.markdown(
                    f'<div class="phase-topic">• {html.escape(str(topic))}</div>',
                    unsafe_allow_html=True
                )

    if selected_career_name not in roadmap_phases:
        st.caption(
            "This is a general roadmap generated from the career's listed "
            "skills. Review the topics against course requirements and "
            "guidance from qualified professionals."
        )


    # =====================================
    # WEEKLY STUDY PLAN
    # =====================================

    st.write("")
    st.markdown(
        '<div class="roadmap-section-heading">Your Weekly Study Plan</div>',
        unsafe_allow_html=True
    )
    st.markdown(
        '<div class="roadmap-section-caption">A suggested way to divide your available study time between learning, practice and revision.</div>',
        unsafe_allow_html=True
    )

    study_hours = str(active_profile.get("study_hours", "")).strip().lower()

    if "<3" in study_hours or "less than 3" in study_hours:
        weekly_hours = 2
    elif "3–5" in study_hours or "3-5" in study_hours:
        weekly_hours = 4
    elif "6–10" in study_hours or "6-10" in study_hours:
        weekly_hours = 8
    elif "11–15" in study_hours or "11-15" in study_hours:
        weekly_hours = 13
    elif ">15" in study_hours or "more than 15" in study_hours:
        weekly_hours = 16
    else:
        weekly_hours = None

    if weekly_hours is not None:

        learning_minutes = round(weekly_hours * 60 * 0.50)
        practice_minutes = round(weekly_hours * 60 * 0.375)
        revision_minutes = (
            weekly_hours * 60
            - learning_minutes
            - practice_minutes
        )

        def format_time(minutes):
            hours = minutes // 60
            remaining_minutes = minutes % 60

            if hours and remaining_minutes:
                return f"{hours} hr {remaining_minutes} min"
            elif hours:
                return f"{hours} hr"
            else:
                return f"{remaining_minutes} min"

        st.markdown(
            f"**Estimated available study time: {weekly_hours} hours per week**"
        )

        weekly_data = [
            (
                "📖 Learning",
                learning_minutes,
                "Study the topics listed in your current roadmap phase.",
                "50% of your estimated weekly study time"
            ),
            (
                "💻 Practice",
                practice_minutes,
                "Solve exercises, use learning tools and work on projects.",
                "37.5% of your estimated weekly study time"
            ),
            (
                "🔄 Revision",
                revision_minutes,
                "Review notes, revisit difficult topics and test your understanding.",
                "12.5% of your estimated weekly study time"
            )
        ]

        weekly_columns = st.columns(3)

        for index, (column, item) in enumerate(zip(weekly_columns, weekly_data)):

            title, minutes, description, percentage = item

            with column:
                with st.container(border=True, key=f"weekly_card_{index}"):

                    st.markdown(f"### {title}")

                    st.metric(
                        "Weekly Time",
                        format_time(minutes)
                    )

                    st.write(description)
                    st.caption(percentage)

        st.caption(
            "This is a suggested weekly time allocation. "
            "The selected hours are estimates based on your saved study-time range."
        )

    else:
        st.warning(
            "Your saved weekly study-time value could not be recognised. "
            "Please check your profile."
        )


    # =====================================
    # PRACTICAL PROJECTS
    # =====================================

    st.write("")
    st.markdown(
        '<div class="roadmap-section-heading">Practical Projects</div>',
        unsafe_allow_html=True
    )
    st.markdown(
        '<div class="roadmap-section-caption">Apply your knowledge through practical work. Start with beginner projects and progress when you feel ready.</div>',
        unsafe_allow_html=True
    )

    # Read existing project data without modifying the cached JSON object.
    stored_project_data = roadmap_projects.get(
        selected_career_name,
        {}
    )

    if not isinstance(stored_project_data, dict):
        stored_project_data = {}

    fallback_projects = build_fallback_projects(
        selected_career_name,
        required_skills
    )

    # Make a separate dictionary for the selected career.
    # Keep existing project lists and fill only missing levels.
    career_project_data = {}

    for level in ["beginner", "intermediate", "advanced"]:

        existing_projects = stored_project_data.get(level, [])

        if isinstance(existing_projects, list) and existing_projects:
            career_project_data[level] = existing_projects
        else:
            career_project_data[level] = fallback_projects[level]

    project_levels = [
        (
            "beginner",
            "🟢 Beginner Projects",
            "Start with these projects to understand the basic concepts.",
            "project_card_beginner"
        ),
        (
            "intermediate",
            "🟡 Intermediate Projects",
            "Combine multiple skills and solve more detailed problems.",
            "project_card_intermediate"
        ),
        (
            "advanced",
            "🔵 Advanced Projects",
            "Apply your knowledge to larger and more complete projects.",
            "project_card_advanced"
        )
    ]

    project_columns = st.columns(3)

    for index, (level_key, level_title, level_description, card_key) in enumerate(project_levels):

        projects = career_project_data[level_key]

        with project_columns[index]:
            with st.container(border=True, key=card_key):

                st.markdown(f"### {level_title}")
                st.caption(level_description)

                st.divider()

                for project_index, project in enumerate(projects, start=1):
                    st.markdown(
                        f"**{project_index}. {html.escape(str(project))}**"
                    )

                st.caption(f"Total projects: {len(projects)}")

    if selected_career_name not in roadmap_projects:
        st.caption(
            "These are general project suggestions generated from the "
            "career name and its listed skills. They have not been "
            "individually researched or verified for this career."
        )


    # =====================================
    # CERTIFICATIONS
    # =====================================

    st.write("")
    st.markdown(
        '<div class="roadmap-section-heading">Suggested Certifications</div>',
        unsafe_allow_html=True
    )
    st.markdown(
        '<div class="roadmap-section-caption">Optional certifications that may help you build and demonstrate relevant knowledge.</div>',
        unsafe_allow_html=True
    )

    certifications = convert_to_list(
        selected_career.get("certifications", [])
    )

    with st.container(border=True, key="certification_card"):

        if certifications:
            for certification in certifications:
                st.markdown(f"🎓 {certification}")

            st.caption(
                "Check the issuing organisation's official website for current "
                "eligibility, fees and examination details."
            )
        else:
            st.info("Certification suggestions are not available yet.")


    # =====================================
    # ADDITIONAL CAREER GUIDANCE
    # =====================================

    st.write("")
    st.markdown(
        '<div class="roadmap-section-heading">Additional Career Preparation</div>',
        unsafe_allow_html=True
    )
    st.markdown(
        '<div class="roadmap-section-caption">Build practical experience and prepare to present your skills professionally.</div>',
        unsafe_allow_html=True
    )

    practical_experience = convert_to_list(
        selected_career.get("practical_experience", [])
    )

    with st.container(border=True, key="preparation_card"):

        if practical_experience:

            for experience in practical_experience:
                st.markdown(f"✓ {experience}")

        else:
            st.write("Explore internships, practical assignments and portfolio work.")

        st.divider()

        st.write(
            "Continue building your knowledge, documenting your projects "
            "and developing your professional skills."
        )

        st.caption(
            "This roadmap is a learning guide, not a guarantee of employment."
        )


# =====================================
# FOOTER
# =====================================

st.write("")
st.divider()

st.caption(
    "AI Career Navigator | Learn step by step. Build skills. Explore opportunities."
)
