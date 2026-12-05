import streamlit as st
import sys
import html
from pathlib import Path

# =====================================
# PROJECT PATH AND IMPORTS
# =====================================

BASE_DIR = Path(__file__).parent.parent
sys.path.append(str(BASE_DIR))

from modules.database import initialize_database, get_profile
from modules.recommendation_engine import get_recommendations
from modules.character_guide import (
    apply_castle_background,
    render_character_guide,
    render_sidebar,
)

# =====================================
# PAGE CONFIGURATION
# =====================================

st.set_page_config(
    page_title="Career Recommendations | Career Navigator",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)

initialize_database()

# =====================================
# LOAD GLOBAL CSS & HALL OF PROPHECIES BACKDROP
# =====================================

CSS_FILE = BASE_DIR / "assets" / "style.css"
if CSS_FILE.exists():
    st.markdown(f"<style>{CSS_FILE.read_text(encoding='utf-8')}</style>", unsafe_allow_html=True)

apply_castle_background("bg_recommendations.jpg")

# =====================================
# RECOMMENDATION PAGE DESIGN (LIGHT-LAVENDER FROSTED BOXES)
# =====================================

st.markdown("""
<style>
.magic-hero-cutout-sm {
    height: 250px;
    width: auto;
    object-fit: contain;
    flex-shrink: 0;
    filter: drop-shadow(0 0 20px rgba(245, 201, 107, 0.45)) drop-shadow(0 12px 24px rgba(8, 12, 34, 0.72));
    animation: hoverBob 3.2s ease-in-out infinite;
}

.rec-hero-left {
    padding: 8px 6px 4px;
}

.rec-pill {
    display: inline-block;
    color: #f5c96b;
    background: rgba(15, 22, 54, 0.75);
    border: 1px solid rgba(245, 201, 107, 0.48);
    border-radius: 30px;
    padding: 6px 15px;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 1.2px;
    margin-bottom: 10px;
}

.rec-hero-left h1 {
    font-family: 'Playfair Display', Georgia, serif !important;
    font-size: clamp(30px, 3.2vw, 44px) !important;
    color: #ffffff !important;
    margin: 4px 0 8px 0 !important;
    text-shadow: 0 0 20px rgba(255,255,255,0.28), 0 4px 20px rgba(4,7,22,0.92);
}

.rec-hero-left h1 span {
    color: #ffd97d;
    font-style: italic;
}

.rec-hero-left p {
    color: #e9eeff !important;
    font-size: 15px;
    line-height: 1.6;
    margin-bottom: 12px;
}

.section-kicker {
    color: #f5c96b;
    font-size: 12px;
    font-weight: 800;
    letter-spacing: 1.3px;
    text-transform: uppercase;
    margin-bottom: 4px;
}

.section-subtitle {
    color: #dce3ff !important;
    font-size: 14px;
    line-height: 1.65;
    margin-bottom: 16px;
}

/* Light-Lavender Frosted Boxes (Matches Assessment Page) */
.st-key-rec_profile_summary,
div[class*="st-key-career_card_"],
.st-key-rec_empty_info {
    background: linear-gradient(105deg, rgba(255,255,255,0.94) 0%, rgba(240,236,255,0.88) 62%, rgba(196,188,248,0.72) 100%) !important;
    border: 1px solid rgba(255, 255, 255, 0.65) !important;
    border-radius: 18px !important;
    padding: 18px 22px !important;
    margin-bottom: 16px !important;
    backdrop-filter: blur(10px) !important;
    box-shadow: 0 10px 30px rgba(5, 8, 24, 0.38), inset 0 0 18px rgba(255, 255, 255, 0.25) !important;
}

.st-key-rec_profile_summary h2,
.st-key-rec_profile_summary h3,
.st-key-rec_profile_summary p,
div[class*="st-key-career_card_"] h2,
div[class*="st-key-career_card_"] h3,
div[class*="st-key-career_card_"] h4,
div[class*="st-key-career_card_"] p,
div[class*="st-key-career_card_"] li,
.st-key-rec_empty_info h3,
.st-key-rec_empty_info p,
.st-key-rec_empty_info li {
    color: #1a2448 !important;
}

.profile-item {
    padding: 10px 13px;
    margin: 5px 0;
    background: rgba(255, 255, 255, 0.85);
    border: 1px solid #d5dcf4;
    border-radius: 10px;
    color: #1a2448;
    font-size: 14px;
    overflow-wrap: anywhere;
}

.profile-item strong {
    color: #172440;
}

.career-number {
    display: inline-block;
    background: linear-gradient(90deg, #5643e8, #7f5af0);
    color: #ffffff;
    padding: 5px 12px;
    border-radius: 20px;
    font-size: 11.5px;
    font-weight: 800;
    letter-spacing: 0.8px;
    margin-bottom: 8px;
}

.career-category {
    display: inline-block;
    background: #e6ddff;
    color: #4b319c;
    border: 1px solid #cbbaff;
    padding: 5px 12px;
    border-radius: 20px;
    font-size: 12px;
    font-weight: 750;
    margin: 0 6px 8px 0;
}

.career-description {
    color: #263653 !important;
    line-height: 1.75;
    font-size: 14.8px;
    font-weight: 500;
}

/* Match Score, Metrics, Skills, Salary, Demand */
.match-panel {
    background: linear-gradient(110deg, #ece8ff, #f6f3ff);
    border: 1px solid #cfc4ff;
    border-radius: 14px;
    padding: 15px 18px;
    margin: 8px 0 14px;
}
.match-panel .match-label { color: #3a4670; font-size: 12.5px; font-weight: 800; }
.match-panel .match-value { color: #5643e8; font-size: 32px; font-weight: 900; margin-top: 2px; }

.match-note {
    color: #263653 !important;
    font-size: 13px;
    background: #eef2ff;
    border-left: 4px solid #5643e8;
    padding: 10px 14px;
    border-radius: 7px;
}

div[data-testid="stMetric"] {
    background: rgba(255, 255, 255, 0.88);
    border: 1px solid #d4dcf4;
    padding: 14px;
    border-radius: 12px;
}
div[data-testid="stMetricLabel"] p { color: #263653 !important; font-weight: 750 !important; }
div[data-testid="stMetricValue"] div { color: #5643e8 !important; font-weight: 900 !important; }

.skill-panel {
    background: rgba(255, 255, 255, 0.88);
    border: 1px solid #d1def1;
    border-radius: 14px;
    padding: 16px;
    height: 100%;
}
.skill-panel.develop { background: rgba(255, 248, 240, 0.92); border-color: #f0d8b9; }
.skill-panel h4 { color: #172440 !important; font-size: 15.5px; font-weight: 800; margin: 0 0 12px; }

.skill-tag { display: inline-block; background: #d7f3e6; color: #105d3f; border: 1px solid #a8dfc5; padding: 6px 10px; border-radius: 20px; margin: 3px; font-size: 12.5px; font-weight: 750; }
.missing-tag { display: inline-block; background: #ffe8c9; color: #814300; border: 1px solid #f0c98f; padding: 6px 10px; border-radius: 20px; margin: 3px; font-size: 12.5px; font-weight: 750; }
.interest-tag { display: inline-block; background: #e9e1ff; color: #4b3298; border: 1px solid #d0c1ff; padding: 6px 10px; border-radius: 20px; margin: 3px; font-size: 12.5px; font-weight: 750; }
.empty-skill { color: #35445f; font-size: 13px; font-weight: 600; }

.information-note {
    color: #263653 !important;
    background: #eef2ff;
    border: 1px solid #d2def0;
    border-radius: 10px;
    padding: 11px 14px;
    font-size: 13px;
    margin-top: 10px;
}

.salary-card {
    background: rgba(255, 255, 255, 0.92);
    border: 1px solid #d5e0f1;
    border-top: 4px solid #5643e8;
    border-radius: 13px;
    padding: 15px;
    min-height: 115px;
}
.salary-card.mid { border-top-color: #8054d5; }
.salary-card.experienced { border-top-color: #279b76; }
.salary-label { color: #263653 !important; font-size: 13px; font-weight: 800; margin-bottom: 8px; }
.salary-value { color: #172f70 !important; font-size: 22px; font-weight: 900; }
.salary-unit { color: #35445f !important; font-size: 12px; font-weight: 650; margin-top: 4px; }

div[class*="st-key-demand_card_"] {
    background: rgba(255, 255, 255, 0.88) !important;
    border: 1px solid #d0c6ff !important;
    border-left: 5px solid #5643e8 !important;
    border-radius: 13px !important;
    padding: 10px 13px !important;
}
.demand-card h4 { color: #39288d !important; font-size: 20px; font-weight: 850; margin: 0 0 5px; }
.demand-card p { color: #263653 !important; font-size: 13px; margin: 0 0 6px; }
.demand-quote { color: #4b3298; font-size: 12px; font-style: italic; font-weight: 700; border-top: 1px solid rgba(87,68,165,0.2); padding-top: 6px; }

.education-path {
    background: rgba(255, 255, 255, 0.92);
    border: 1px solid #d7e1f1;
    border-left: 4px solid #5643e8;
    border-radius: 10px;
    padding: 11px 14px;
    margin: 8px 0;
    color: #172440 !important;
}

.learning-time {
    background: #e6f6ef;
    border: 1px solid #c5e9d8;
    border-radius: 10px;
    padding: 12px 15px;
    color: #174f39 !important;
    font-weight: 650;
}

div[data-testid="stExpander"] {
    background: rgba(255, 255, 255, 0.88) !important;
    border: 1px solid #d7d0f5 !important;
    border-radius: 12px !important;
}
div[data-testid="stExpander"] summary,
div[data-testid="stExpander"] summary p,
div[data-testid="stExpander"] summary span {
    color: #1a2448 !important;
    font-weight: 750 !important;
}

.st-key-generate_recommendations button {
    min-height: 48px !important;
    font-size: 15.5px !important;
    font-weight: 800 !important;
}
</style>
""", unsafe_allow_html=True)

# =====================================
# HELPER FUNCTIONS (PRESERVED)
# =====================================

def safe_text(value):
    return html.escape(str(value))

def display_tags(items, tag_class):
    if not items:
        return '<span class="empty-skill">No items available yet.</span>'
    return "".join(
        f'<span class="{tag_class}">{safe_text(str(item).title())}</span>'
        for item in items
    )

# =====================================
# IDENTICAL SIDEBAR ACROSS ALL PAGES
# =====================================

render_sidebar()

# =====================================
# AUTO-SYNC ASSESSMENT PROFILE IF JUST COMPLETED
# =====================================

if "recommendation_profile" not in st.session_state and st.session_state.get("student_profile"):
    sp = st.session_state["student_profile"]
    st.session_state["recommendation_profile"] = sp
    if sp.get("profile_id"):
        st.session_state["profile_id"] = sp["profile_id"]

# =====================================
# 2-COLUMN HERO (LEFT: TITLE + PROFILE ID, RIGHT: ASTRA)
# =====================================

hero_l, hero_r = st.columns([1.3, 1.1], vertical_alignment="center")

with hero_l:
    st.html("""
    <div class="rec-hero-left">
        <div class="rec-pill">✦ YOUR PROFILE, YOUR POSSIBILITIES</div>
        <h1>Career <span>Recommendations</span></h1>
        <p>
            Discover career options that match your interests, existing skills,
            and educational background.
        </p>
    </div>
    """)

    in_col, btn_col = st.columns([1.2, 1.3], vertical_alignment="bottom")
    with in_col:
        profile_id = st.text_input(
            "Enter your Profile ID",
            value=st.session_state.get("profile_id", ""),
            placeholder="Example: ACN-12345678"
        )
    with btn_col:
        generate_clicked = st.button(
            "🎯 Generate Recommendations",
            use_container_width=True,
            key="generate_recommendations"
        )

with hero_r:
    render_character_guide(
        "astra",
        message="Here are your best career matches! ✨ Expand any card below to explore match scores, skill gaps, salary, and education pathways.",
        hero_mode=True,
        small_hero=True
    )

if generate_clicked:
    if not profile_id.strip():
        st.session_state.pop("recommendation_profile", None)
        st.warning("Please enter your Profile ID.")
    else:
        entered_id = profile_id.strip().upper()
        profile = get_profile(entered_id)
        if profile:
            st.session_state["profile_id"] = entered_id
            st.session_state["recommendation_profile"] = profile
            st.success("Profile found! Your recommendations are ready.")
        else:
            st.session_state.pop("recommendation_profile", None)
            st.error("Profile ID not found. Please check your Profile ID.")

# =====================================
# DISPLAY RECOMMENDATIONS (PRESERVED LOGIC + LIGHT-LAVENDER CARDS)
# =====================================

profile = st.session_state.get("recommendation_profile")

if profile:
    st.markdown('<div class="section-kicker">ASSESSMENT OVERVIEW</div>', unsafe_allow_html=True)

    with st.container(key="rec_profile_summary"):
        st.subheader("👤 Your Profile Summary")
        col1, col2 = st.columns(2)
        with col1:
            st.markdown(f'<div class="profile-item"><strong>Name:</strong> {safe_text(profile.get("name") or "Not provided")}</div>', unsafe_allow_html=True)
            st.markdown(f'<div class="profile-item"><strong>Education:</strong> {safe_text(profile.get("education_level", "Not provided"))}</div>', unsafe_allow_html=True)
            st.markdown(f'<div class="profile-item"><strong>Degree / Stream:</strong> {safe_text(profile.get("degree_or_stream") or "Not provided")}</div>', unsafe_allow_html=True)
        with col2:
            st.markdown(f'<div class="profile-item"><strong>Academic Year:</strong> {safe_text(profile.get("academic_year") or "Not provided")}</div>', unsafe_allow_html=True)
            st.markdown(f'<div class="profile-item"><strong>Weekly Learning Time:</strong> {safe_text(profile.get("study_hours") or "Not provided")}</div>', unsafe_allow_html=True)
            st.markdown(f'<div class="profile-item"><strong>Profile ID:</strong> {safe_text(profile.get("profile_id", ""))}</div>', unsafe_allow_html=True)

    recommendations = get_recommendations(profile, limit=8)

    st.markdown('<div class="section-kicker">CAREER DISCOVERY</div>', unsafe_allow_html=True)
    st.header("🚀 Your Top Career Matches")
    st.markdown(
        '<p class="section-subtitle">Explore the career options that match your assessment answers. Each result includes a score breakdown and useful career information.</p>',
        unsafe_allow_html=True
    )

    if not recommendations:
        st.warning("No career matches were found for your selected interests. Please update your profile with additional interests.")
    else:
        st.info(f"We found {len(recommendations)} career options matching at least one of your selected interests.")

        for index, career in enumerate(recommendations, start=1):
            with st.container(key=f"career_card_{index}"):
                st.markdown(f'<span class="career-number">CAREER OPTION {index}</span>', unsafe_allow_html=True)
                st.subheader(career["career_name"])

                categories = career.get("categories") or [career.get("category", "Other")]
                category_html = "".join(f'<span class="career-category">{safe_text(category)}</span>' for category in categories)
                st.markdown(category_html, unsafe_allow_html=True)
                st.markdown(f'<div class="career-description">{safe_text(career["description"])}</div>', unsafe_allow_html=True)
                st.write("")

                with st.expander("📊 Career Matching Score", expanded=False):
                    st.markdown(
                        f'<div class="match-panel"><div class="match-label">OVERALL PROFILE MATCH</div><div class="match-value">{career["matching_score"]}%</div></div>',
                        unsafe_allow_html=True
                    )
                    st.progress(min(career["matching_score"] / 100, 1.0))
                    score1, score2, score3 = st.columns(3)
                    score1.metric("Interest Match", f'{career["interest_score"]}%')
                    score2.metric("Skill Match", f'{career["skill_score"]}%')
                    score3.metric("Education Path Match", f'{career["education_score"]}%')
                    st.markdown(
                        '<div class="match-note">These are rule-based matching scores, not a probability of getting a job or a guarantee of career success.</div>',
                        unsafe_allow_html=True
                    )

                with st.expander("🧠 Your Skill Analysis", expanded=False):
                    st.markdown(
                        '<p class="section-subtitle" style="color:#263653 !important;">See which skills listed for this career are already present in your profile and which ones you could develop.</p>',
                        unsafe_allow_html=True
                    )
                    skill_col1, skill_col2 = st.columns(2)
                    with skill_col1:
                        st.markdown(
                            f'<div class="skill-panel"><h4>✅ Skills You Already Have</h4>{display_tags(career["matched_skills"], "skill-tag")}</div>',
                            unsafe_allow_html=True
                        )
                    with skill_col2:
                        missing_skills = career["missing_skills"]
                        missing_content = display_tags(missing_skills, "missing-tag") if missing_skills else '<span class="empty-skill">No additional listed skills identified.</span>'
                        st.markdown(
                            f'<div class="skill-panel develop"><h4>📚 Skills You Can Develop</h4>{missing_content}</div>',
                            unsafe_allow_html=True
                        )
                    st.markdown("**🎨 Your Matching Interests**")
                    if career["matched_interests"]:
                        st.markdown(display_tags(career["matched_interests"], "interest-tag"), unsafe_allow_html=True)
                    else:
                        st.caption("No matching interests identified.")

                with st.expander("💰 Salary Information in India", expanded=False):
                    salary = career.get("salary_india", {})
                    if salary:
                        salary1, salary2, salary3 = st.columns(3)
                        salary_data = [
                            (salary1, "Fresher", salary.get("fresher", "N/A"), "salary-card"),
                            (salary2, "Mid-Level", salary.get("mid_level", "N/A"), "salary-card mid"),
                            (salary3, "Experienced", salary.get("experienced", "N/A"), "salary-card experienced"),
                        ]
                        for column, label, value, card_class in salary_data:
                            with column:
                                st.markdown(
                                    f'<div class="{card_class}"><div class="salary-label">{label}</div><div class="salary-value">{safe_text(value)}</div><div class="salary-unit">Lakhs Per Annum (LPA)</div></div>',
                                    unsafe_allow_html=True
                                )
                        if salary.get("note"):
                            st.markdown(f'<div class="information-note">{safe_text(salary.get("note"))}</div>', unsafe_allow_html=True)
                        st.markdown(
                            '<div class="information-note">These are indicative project estimates, not live-verified salary data. Actual salaries vary by location, employer, skills and experience.</div>',
                            unsafe_allow_html=True
                        )
                    else:
                        st.caption("Salary information is not available.")

                with st.expander("📈 Career Demand", expanded=False):
                    demand = str(career.get("demand_level", "Not available"))
                    demand_key = demand.strip().lower()
                    if "high" in demand_key:
                        demand_image = "high_demand.png"
                        demand_explanation = "Strong interest is reported across this field, though openings vary by role and location."
                        demand_quote = "“Strong demand creates opportunities—but your skills help you stand out.”"
                    elif "moderate" in demand_key and "grow" in demand_key:
                        demand_image = "moderate_growth_demand.png"
                        demand_explanation = "Opportunities are developing gradually, with demand differing by specialisation and experience."
                        demand_quote = "“Steady learning can turn emerging opportunities into future progress.”"
                    elif "grow" in demand_key:
                        demand_image = "growing_demand.png"
                        demand_explanation = "Demand is increasing as organisations adopt more skills and services in this area."
                        demand_quote = "“A field in motion rewards those who keep learning.”"
                    elif "steady" in demand_key:
                        demand_image = "steady_demand.png"
                        demand_explanation = "This field has continuing needs, with openings depending on location and experience."
                        demand_quote = "“Consistent opportunities favour reliability and experience.”"
                    elif "variable" in demand_key:
                        demand_image = "variable_demand.png"
                        demand_explanation = "Opportunities can rise or fall with market conditions, projects and industry changes."
                        demand_quote = "“When the market changes, adaptability matters.”"
                    else:
                        demand_image = "moderate_growth_demand.png"
                        demand_explanation = "Demand information is limited; opportunities can differ by location, employer and specialisation."
                        demand_quote = "“Build useful skills and stay ready for new openings.”"

                    demand_image_path = BASE_DIR / "images" / demand_image
                    with st.container(key=f"demand_card_{index}"):
                        demand_text_col, demand_image_col = st.columns([3.2, 1])
                        with demand_text_col:
                            st.markdown(
                                f'<div class="demand-card"><h4>{safe_text(demand)}</h4><p>{safe_text(demand_explanation)}</p><div class="demand-quote">{safe_text(demand_quote)}</div></div>',
                                unsafe_allow_html=True
                            )
                        with demand_image_col:
                            if demand_image_path.exists():
                                st.image(str(demand_image_path), width=145)
                    st.caption("Demand labels are qualitative indicators, not live job-opening statistics or guarantees of employment.")

                with st.expander("🎓 Education Pathways", expanded=False):
                    education_paths = career.get("education_paths", [])
                    education_duration = career.get("education_duration", {})
                    if education_paths:
                        for path in education_paths:
                            duration = education_duration.get(path, "Duration depends on the selected institution and programme.")
                            st.markdown(f'<div class="education-path"><strong>{safe_text(path)}</strong><br><span>{safe_text(duration)}</span></div>', unsafe_allow_html=True)
                    else:
                        st.caption("Education pathways are not available.")
                    st.markdown("**⏱️ Additional Learning Time**")
                    additional_time = career.get("additional_learning_time", "Not specified")
                    st.markdown(f'<div class="learning-time">{safe_text(additional_time)}</div>', unsafe_allow_html=True)

                with st.expander("📋 Job Responsibilities"):
                    for item in career.get("job_responsibilities", []):
                        st.markdown(f"- {item}")

                with st.expander("📈 Career Growth and Progression"):
                    for step_number, step in enumerate(career.get("career_progression", []), start=1):
                        st.markdown(f"**{step_number}.** {step}")

                with st.expander("📚 Recommended Certifications"):
                    for certification in career.get("certifications", []):
                        st.markdown(f"- {certification}")
                    st.caption("These are learning options. Not every certification is compulsory for entering the career.")

                with st.expander("💻 Practical Project Ideas"):
                    for project in career.get("practical_projects", []):
                        st.markdown(f"- {project}")

                with st.expander("🏢 Practical Experience Suggestions"):
                    for experience in career.get("practical_experience", []):
                        st.markdown(f"- {experience}")

                with st.expander("🏭 Example Employers"):
                    for employer in career.get("example_employers", []):
                        st.markdown(f"- {employer}")
                    st.caption("These are examples of organisations associated with these fields, not confirmed current vacancies.")

                with st.expander("🗺️ Suggested Learning Direction"):
                    for direction in career.get("learning_direction", []):
                        st.markdown(f"- {direction}")

    with st.expander("ℹ️ How Is the Career Matching Score Calculated?"):
        st.markdown("""
        The recommendation engine calculates the overall matching score using three factors:

        | Matching Factor | Weight |
        |---|---:|
        | Interest Match | 40% |
        | Skill Match | 40% |
        | Education Path Match | 20% |
        | **Total** | **100%** |
        """)

else:
    with st.container(key="rec_empty_info"):
        st.subheader("✨ What You Will Discover")
        st.markdown("""
        Enter your saved Profile ID above (or complete the Career Assessment) to view:
        - Career options matching your interests.
        - Your existing skills and skills to develop.
        - Education pathways and course durations.
        - Indicative salary information in India, demand outlook, certifications, and project ideas.
        """)