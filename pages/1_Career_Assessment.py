import streamlit as st
from pathlib import Path
import sys

# =====================================
# PROJECT PATH & IMPORTS
# =====================================

BASE_DIR = Path(__file__).parent.parent
sys.path.append(str(BASE_DIR))

from modules.database import initialize_database, save_profile
from modules.character_guide import (
    apply_castle_background,
    load_asset_data_uri,
    render_character_guide,
    render_sidebar,
)

initialize_database()

# =====================================
# PAGE CONFIGURATION
# =====================================

st.set_page_config(
    page_title="Career Assessment",
    page_icon="📝",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =====================================
# LOAD GLOBAL CSS & LIBRARY BACKDROP
# =====================================

CSS_FILE = BASE_DIR / "assets" / "style.css"
if CSS_FILE.exists():
    st.markdown(f"<style>{CSS_FILE.read_text(encoding='utf-8')}</style>", unsafe_allow_html=True)

apply_castle_background("bg_library.jpg")

# =====================================
# ASSESSMENT PAGE STYLING
# =====================================

box1_art = load_asset_data_uri("ref_assets/box_castle.png")
box2_art = load_asset_data_uri("ref_assets/box_crystal.png")
box3_art = load_asset_data_uri("ref_assets/box_quill.png")
box4_art = load_asset_data_uri("ref_assets/box_hourglass.png")
box5_art = load_asset_data_uri("ref_assets/box_hat.png")

def _box_bg_css(uri: str) -> str:
    if uri:
        return (
            f'background: url("{uri}") right center / auto 94% no-repeat, '
            f'linear-gradient(105deg, rgba(255,255,255,0.92) 0%, rgba(240,236,255,0.86) 62%, rgba(190,182,248,0.58) 100%) !important;'
        )
    return 'background: linear-gradient(105deg, rgba(255,255,255,0.92) 0%, rgba(240,236,255,0.86) 62%, rgba(190,182,248,0.58) 100%) !important;'

st.markdown(f"""
<style>
.magic-hero-guide {{
    margin-left: -24px;
}}

.magic-guide-bubble {{
    margin-left: 10px !important;
}}

.magic-hero-cutout-sm {{
    height: 235px;
    width: auto;
    object-fit: contain;
    flex-shrink: 0;
    filter: drop-shadow(0 0 20px rgba(245, 201, 107, 0.45)) drop-shadow(0 12px 24px rgba(8, 12, 34, 0.72));
    animation: hoverBob 3.2s ease-in-out infinite;
}}

.assess-hero-right {{
    text-align: center;
    padding: 14px 10px 6px;
}}

.assess-pill {{
    display: inline-block;
    color: #f5c96b;
    background: rgba(15, 22, 54, 0.72);
    border: 1px solid rgba(245, 201, 107, 0.45);
    border-radius: 30px;
    padding: 6px 15px;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 1.2px;
    margin-bottom: 10px;
}}

.assess-hero-right h1 {{
    font-family: 'Playfair Display', Georgia, serif !important;
    font-size: clamp(30px, 3.3vw, 44px) !important;
    color: #ffffff !important;
    margin: 4px 0 8px 0 !important;
    text-shadow: 0 0 20px rgba(255,255,255,0.28), 0 4px 20px rgba(4,7,22,0.92);
}}

.assess-hero-right h1 span {{
    color: #ffd97d;
    font-style: italic;
}}

.assess-hero-right p {{
    color: #e9eeff !important;
    font-size: 15px;
    line-height: 1.6;
    max-width: 560px;
    margin: 0 auto 12px;
}}

/* 5 Translucent Frosted Lavender Boxes with Soft Blended Edges */
.st-key-assessment_box_1,
.st-key-assessment_box_2,
.st-key-assessment_box_3,
.st-key-assessment_box_4,
.st-key-assessment_box_5 {{
    border: 1px solid rgba(255, 255, 255, 0.60) !important;
    border-radius: 18px !important;
    padding: 18px 22px !important;
    margin-bottom: 14px !important;
    backdrop-filter: blur(10px) !important;
    box-shadow: 0 10px 30px rgba(5, 8, 24, 0.35), inset 0 0 18px rgba(255, 255, 255, 0.25) !important;
}}

.st-key-assessment_box_1 {{ {_box_bg_css(box1_art)} }}
.st-key-assessment_box_2 {{ {_box_bg_css(box2_art)} }}
.st-key-assessment_box_3 {{ {_box_bg_css(box3_art)} }}
.st-key-assessment_box_4,
.st-key-assessment_box_5 {{
    min-height: 195px !important;
}}
.st-key-assessment_box_4 {{ {_box_bg_css(box4_art)} }}
.st-key-assessment_box_5 {{ {_box_bg_css(box5_art)} }}

/* One-line headings & readable dark text inside the 5 boxes */
div[class*="st-key-assessment_box_"] h3 {{
    color: #1a2448 !important;
    font-size: 18.5px !important;
    white-space: nowrap !important;
    margin-bottom: 6px !important;
}}

div[class*="st-key-assessment_box_"] label,
div[class*="st-key-assessment_box_"] p {{
    color: #1a2448 !important;
}}

div[class*="st-key-assessment_box_"] .stSelectbox,
div[class*="st-key-assessment_box_"] .stMultiSelect,
div[class*="st-key-assessment_box_"] .stTextInput {{
    max-width: 68%;
}}

@media (max-width: 768px) {{
    div[class*="st-key-assessment_box_"] h3 {{
        white-space: normal !important;
    }}
    div[class*="st-key-assessment_box_"] .stSelectbox,
    div[class*="st-key-assessment_box_"] .stMultiSelect,
    div[class*="st-key-assessment_box_"] .stTextInput {{
        max-width: 100%;
    }}
}}

/* Multiselect selected chips */
div[data-baseweb="tag"] {{
    background: #e7ebff !important;
    border: 1px solid #c6d0ff !important;
}}
div[data-baseweb="tag"] span {{
    color: #2f4396 !important;
}}

/* Saved Summary Card */
.st-key-assessment_summary_card {{
    background: rgba(16, 22, 54, 0.88) !important;
    border: 1.5px solid rgba(245, 201, 107, 0.48) !important;
    border-radius: 18px !important;
    padding: 22px 26px !important;
    margin-top: 16px !important;
}}

.st-key-assessment_submit button,
.st-key-view_recommendations button {{
    min-height: 48px !important;
    font-size: 16px !important;
    font-weight: 800 !important;
}}
</style>
""", unsafe_allow_html=True)

# =====================================
# IDENTICAL SIDEBAR ACROSS ALL PAGES
# =====================================

render_sidebar()

# =====================================
# HERO HEADER + SWINGING ORION ON CLOUD
# =====================================

hero_l, hero_r = st.columns([1.05, 1.35], vertical_alignment="center")

with hero_l:
    render_character_guide(
        "orion",
        message="Fill in your details below to discover your career recommendations—then click <b>Submit and Save Assessment</b>!",
        hero_mode=True,
        small_hero=True
    )

with hero_r:
    st.html("""
    <div class="assess-hero-right">
        <div class="assess-pill">✦ YOUR CAREER JOURNEY STARTS HERE</div>
        <h1>Let's Discover Your <span>Potential</span></h1>
        <p>
            Discover career possibilities based on your education,
            interests, abilities and create a personalized learning roadmap.
        </p>
    </div>
    """)

# =====================================
# 1. EDUCATION
# =====================================

with st.container(key="assessment_box_1"):
    st.subheader("🎓 1. Your Education")

    education_level = st.selectbox(
        "Which option describes your current education?",
        [
            "Select education level",
            "School Student (Class 8–10)",
            "Higher Secondary Student (Class 11–12)",
            "Diploma Student",
            "Undergraduate Student",
            "Postgraduate Student",
            "Graduate",
            "Career Explorer"
        ]
    )

    degree_or_stream = ""
    academic_year = ""
    class10_pathway = ""
    subject_combination = ""

    if education_level == "School Student (Class 8–10)":
        academic_year = st.selectbox("Which class are you studying in?", ["Class 8", "Class 9", "Class 10"])
        class10_pathway = st.selectbox(
            "Which pathway are you interested in exploring?",
            ["Not decided", "Science", "Commerce", "Arts / Humanities", "Diploma / Vocational"]
        )

    elif education_level == "Higher Secondary Student (Class 11–12)":
        academic_year = st.selectbox("Which class are you studying in?", ["Class 11", "Class 12"])
        degree_or_stream = st.selectbox(
            "Select your stream",
            ["Science", "Commerce", "Arts / Humanities", "Vocational", "Not decided"]
        )

        if degree_or_stream == "Science":
            subject_combination = st.selectbox(
                "Select your Science subject combination",
                ["PCM", "PCB", "PCMB", "Other Science Combination"]
            )
            st.caption("PCM: Physics, Chemistry, Mathematics | PCB: Physics, Chemistry, Biology | PCMB: Physics, Chemistry, Mathematics and Biology")
        elif degree_or_stream == "Commerce":
            subject_combination = st.selectbox(
                "Select your Commerce subject combination",
                ["Commerce with Mathematics", "Commerce without Mathematics", "Commerce with Computer Science", "Other Commerce Combination"]
            )
        elif degree_or_stream == "Arts / Humanities":
            subject_combination = st.selectbox(
                "Select your Arts / Humanities subject combination",
                [
                    "History, Political Science and Geography",
                    "History, Political Science and Economics",
                    "Psychology, Sociology and Political Science",
                    "English, Psychology and Sociology",
                    "Other Arts / Humanities Combination"
                ]
            )
        elif degree_or_stream == "Vocational":
            subject_combination = st.text_input("Enter your vocational subject combination", placeholder="Enter your subjects")

    elif education_level == "Diploma Student":
        degree_or_stream = st.text_input("Which diploma course are you pursuing?", placeholder="Example: Diploma in Computer Engineering")
        academic_year = st.selectbox("Which year are you studying in?", ["First Year", "Second Year", "Third Year", "Other"])

    elif education_level == "Undergraduate Student":
        degree_or_stream = st.selectbox("Which degree are you pursuing?", ["BSc", "BCom", "BA", "BCA", "BBA", "BE", "BTech", "BSc AIML", "Other"])
        academic_year = st.selectbox("Which year are you studying in?", ["First Year (FY)", "Second Year (SY)", "Third Year (TY)", "Fourth Year", "Other"])

    elif education_level == "Postgraduate Student":
        degree_or_stream = st.text_input("Which postgraduate course are you pursuing?", placeholder="Example: MSc Computer Science, MBA")
        academic_year = st.selectbox("Which year are you studying in?", ["First Year", "Second Year", "Other"])

    elif education_level == "Graduate":
        degree_or_stream = st.text_input("Which degree have you completed?", placeholder="Enter your completed degree")
        academic_year = st.selectbox("When did you graduate?", [str(year) for year in range(2020, 2028)])

    elif education_level == "Career Explorer":
        degree_or_stream = st.selectbox(
            "What is your highest completed qualification?",
            ["Below Class 10", "Class 10", "Class 12", "Diploma", "Undergraduate Degree", "Postgraduate Degree", "Other"]
        )

# =====================================
# 2. INTERESTS
# =====================================

with st.container(key="assessment_box_2"):
    st.subheader("⭐ 2. Your Interests")
    st.write("Select the activities, subjects or career areas that interest you. You can select multiple options.")

    interests = st.multiselect(
        "What are you interested in?",
        [
            "Arts, Drawing and Creativity",
            "Sports and Fitness",
            "Teaching and Education",
            "Business and Entrepreneurship",
            "Computers and Technology (apps, websites and software)",
            "Science and Research",
            "Healthcare and Helping People",
            "Law and Government",
            "Banking and Finance",
            "Agriculture and Environment",
            "Fashion and Design",
            "Media and Communication",
            "Travel and Hospitality",
            "Engineering and Construction",
            "Artificial Intelligence and Machine Learning",
            "Data Science and Analytics",
            "Cybersecurity and Digital Safety",
            "Writing and Literature",
            "Music and Performing Arts",
            "Psychology and Human Behaviour",
            "Social Work and Community Development",
            "Automobiles and Transportation",
            "Architecture and Interior Design",
            "Defence and Public Services",
            "Sales and Marketing"
        ]
    )

    other_interests = st.text_input("Any other interests? (Optional)", placeholder="Enter other interests separated by commas")

# =====================================
# 3. EXISTING SKILLS
# =====================================

with st.container(key="assessment_box_3"):
    st.subheader("⚙️ 3. Your Existing Skills")
    st.write("Select the skills you already have. You do not need to be an expert in them.")

    skills = st.multiselect(
        "Which skills do you currently have?",
        [
            "Communication", "Public Speaking", "Writing", "Reading and Research",
            "Mathematics", "Logical Thinking", "Problem Solving", "Critical Thinking",
            "Creativity", "Teamwork", "Leadership", "Time Management", "Decision Making",
            "Adaptability", "Drawing and Sketching", "Photography", "Video Editing",
            "Content Creation", "Graphic Design", "Presentation Skills", "Computer Basics",
            "Typing", "Microsoft Word", "Microsoft Excel", "PowerPoint", "Digital Marketing",
            "Customer Service", "Organisation and Planning", "Python", "Java",
            "C Programming", "C++", "HTML and CSS", "JavaScript", "SQL",
            "Data Analysis", "Machine Learning", "Attention to Detail", "Empathy",
            "Networking", "Science"
        ]
    )

    other_skills = st.text_input("Any other skills? (Optional)", placeholder="Enter additional skills separated by commas")

# =====================================
# 4 & 5. LEARNING AVAILABILITY + ADDITIONAL DETAILS
# =====================================

col_avail, col_details = st.columns(2, gap="medium")

with col_avail:
    with st.container(key="assessment_box_4"):
        st.subheader("🕒 4. Your Learning Availability")
        study_hours = st.selectbox(
            "How much time can you spend learning each week?",
            ["Less than 3 hours", "3–5 hours", "6–10 hours", "11–15 hours", "More than 15 hours"]
        )

with col_details:
    with st.container(key="assessment_box_5"):
        st.subheader("👤 5. Additional Details")
        name = st.text_input("Your name (Optional)", placeholder="Enter your name")

# =====================================
# MATCHING LABEL CONVERSION (PRESERVED)
# =====================================

interest_mapping = {
    "Arts, Drawing and Creativity": "Arts/Drawing",
    "Sports and Fitness": "Sports",
    "Teaching and Education": "Teaching",
    "Business and Entrepreneurship": "Business",
    "Computers and Technology (apps, websites and software)": "Computers/Technology",
    "Science and Research": "Science/Research",
    "Healthcare and Helping People": "Healthcare",
    "Law and Government": "Law/Government",
    "Banking and Finance": "Banking/Finance",
    "Agriculture and Environment": "Agriculture/Environment",
    "Fashion and Design": "Fashion/Design",
    "Media and Communication": "Media/Communication",
    "Travel and Hospitality": "Travel/Hospitality",
    "Engineering and Construction": "Engineering/Construction",
    "Artificial Intelligence and Machine Learning": "AI/ML",
    "Data Science and Analytics": "Data Science",
    "Cybersecurity and Digital Safety": "Cybersecurity",
    "Writing and Literature": "Writing/Literature",
    "Music and Performing Arts": "Music/Performing Arts",
    "Psychology and Human Behaviour": "Psychology/Human Behaviour",
    "Social Work and Community Development": "Social Work",
    "Automobiles and Transportation": "Automobiles",
    "Architecture and Interior Design": "Architecture/Interior",
    "Defence and Public Services": "Defence/Public Services",
    "Sales and Marketing": "Sales/Marketing"
}

skill_mapping = {
    "Drawing and Sketching": "Drawing",
    "Microsoft Excel": "Excel",
    "Organisation and Planning": "Planning",
    "C Programming": "C"
}

# =====================================
# SUBMIT AND SAVE ASSESSMENT (PRESERVED)
# =====================================

if st.button("🎯 Submit and Save Assessment", use_container_width=True, key="assessment_submit"):
    if education_level == "Select education level":
        st.warning("Please select your education level.")
    elif not interests and not other_interests.strip():
        st.warning("Please select or enter at least one interest.")
    else:
        all_interests = [interest_mapping.get(item, item) for item in interests]
        if other_interests.strip():
            all_interests.extend([item.strip() for item in other_interests.split(",") if item.strip()])

        all_skills = [skill_mapping.get(item, item) for item in skills]
        if other_skills.strip():
            all_skills.extend([item.strip() for item in other_skills.split(",") if item.strip()])

        if degree_or_stream == "Arts / Humanities":
            degree_or_stream = "Arts/Humanities"

        student_profile = {
            "name": name.strip(),
            "education_level": education_level,
            "degree_or_stream": degree_or_stream,
            "academic_year": academic_year,
            "class10_pathway": class10_pathway,
            "subject_combination": subject_combination,
            "interests": all_interests,
            "skills": all_skills,
            "study_hours": study_hours
        }

        profile_id = save_profile(student_profile)
        student_profile["profile_id"] = profile_id
        st.session_state["student_profile"] = student_profile
        st.session_state["assessment_completed"] = True
        st.success("Your assessment has been saved successfully!")

# =====================================
# DISPLAY SAVED PROFILE (PRESERVED)
# =====================================

if st.session_state.get("assessment_completed", False):
    profile = st.session_state["student_profile"]

    with st.container(key="assessment_summary_card"):
        st.subheader("📋 Your Assessment Summary")
        st.success("Your Profile ID: " + profile["profile_id"])

        if profile["name"]:
            st.write(f"**Name:** {profile['name']}")
        st.write(f"**Education:** {profile['education_level']}")

        if profile.get("class10_pathway"):
            st.write(f"**Preferred Class 10 Pathway:** {profile['class10_pathway']}")
        if profile.get("subject_combination"):
            st.write(f"**Subject Combination:** {profile['subject_combination']}")
        if profile["degree_or_stream"]:
            st.write(f"**Course / Stream:** {profile['degree_or_stream']}")
        if profile["academic_year"]:
            st.write(f"**Class / Academic Year:** {profile['academic_year']}")

        st.write("**Interests:** " + ", ".join(profile["interests"]))
        st.write("**Skills:** " + (", ".join(profile["skills"]) if profile["skills"] else "Not specified"))
        st.write(f"**Weekly Learning Time:** {profile['study_hours']}")

        st.info("Your profile is saved in the database. Keep your Profile ID to retrieve it later.")

        if st.button("🎯 View My Career Recommendations", use_container_width=True, key="view_recommendations"):
            st.switch_page("pages/3_Career_Recommendations.py")