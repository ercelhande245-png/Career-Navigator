import streamlit as st
import sys
from pathlib import Path

# =====================================
# PAGE CONFIGURATION
# =====================================

st.set_page_config(
    page_title="Retrieve My Profile",
    page_icon="🔎",
    layout="wide"
)

# =====================================
# PROJECT PATH AND DATABASE IMPORT
# =====================================

BASE_DIR = Path(__file__).parent.parent
sys.path.append(str(BASE_DIR))

from modules.character_guide import apply_castle_background, render_character_guide, render_sidebar
from modules.database import (
    initialize_database,
    get_profile,
    update_profile
)

initialize_database()

# =====================================
# LOAD CUSTOM CSS
# =====================================

css_path = BASE_DIR / "assets" / "style.css"

if css_path.exists():
    st.markdown(f"<style>{css_path.read_text(encoding='utf-8')}</style>", unsafe_allow_html=True)

apply_castle_background("bg_retrieve_profile.jpg")

st.markdown("""
<style>
.magic-hero-cutout-sm {
    height: 235px;
    width: auto;
    object-fit: contain;
    flex-shrink: 0;
    filter: drop-shadow(0 0 20px rgba(245, 201, 107, 0.45)) drop-shadow(0 12px 24px rgba(8, 12, 34, 0.72));
    animation: hoverBob 3.2s ease-in-out infinite;
}
.page-hero-box {
    padding: 10px 8px 6px;
}
.page-hero-pill {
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
.page-hero-box h1 {
    font-family: 'Playfair Display', Georgia, serif !important;
    font-size: clamp(30px, 3.2vw, 44px) !important;
    color: #ffffff !important;
    margin: 4px 0 8px 0 !important;
    text-shadow: 0 0 20px rgba(255,255,255,0.28), 0 4px 20px rgba(4,7,22,0.92);
}
.page-hero-box h1 span { color: #ffd97d; font-style: italic; }
.page-hero-box p { color: #e9eeff !important; font-size: 15px; line-height: 1.6; }

/* Light-Lavender Frosted Glass Boxes */
.st-key-saved_assessment_card,
.st-key-edit_profile_card {
    background: linear-gradient(105deg, rgba(255,255,255,0.94) 0%, rgba(240,236,255,0.88) 62%, rgba(196,188,248,0.72) 100%) !important;
    border: 1px solid rgba(255, 255, 255, 0.65) !important;
    border-radius: 18px !important;
    padding: 20px 24px !important;
    margin-bottom: 16px !important;
    backdrop-filter: blur(10px) !important;
    box-shadow: 0 10px 30px rgba(5, 8, 24, 0.38), inset 0 0 18px rgba(255, 255, 255, 0.25) !important;
}

.st-key-saved_assessment_card h2,
.st-key-saved_assessment_card h3,
.st-key-saved_assessment_card p,
.st-key-edit_profile_card h2,
.st-key-edit_profile_card h3,
.st-key-edit_profile_card label,
.st-key-edit_profile_card p {
    color: #1a2448 !important;
}

.st-key-retrieve_profile_button button,
.st-key-update_profile_button button {
    font-weight: 700 !important;
    color: #ffffff !important;
}

.st-key-retrieve_profile_button button p,
.st-key-update_profile_button button p {
    font-weight: 700 !important;
    color: #ffffff !important;
}
</style>
""", unsafe_allow_html=True)

# =====================================
# SIDEBAR NAVIGATION
# =====================================

render_sidebar()

# =====================================
# PAGE HEADER
# =====================================

hero_l, hero_r = st.columns([1.05, 1.35], vertical_alignment="center")
with hero_l:
    render_character_guide(
        "sera",
        message="Welcome back! 🦉 Enter your Profile ID below to summon and update your saved assessment!",
        hero_mode=True,
        small_hero=True
    )
with hero_r:
    st.html("""
    <div class="page-hero-box">
        <div class="page-hero-pill">✦ WELCOME BACK</div>
        <h1>Retrieve <span>My Profile</span></h1>
        <p>Enter the Profile ID you received after submitting your Career Assessment to view or update your details.</p>
    </div>
    """)
st.divider()

# =====================================
# PROFILE ID INPUT
# =====================================

profile_id_input = st.text_input(
    "Enter Your Profile ID",
    placeholder="Example: ACN-12AB34CD"
)

if st.button(
    "Retrieve Profile",
    type="primary",
    key="retrieve_profile_button"
):

    entered_id = profile_id_input.strip().upper()

    if not entered_id:
        st.warning("Please enter your Profile ID.")
    else:
        profile = get_profile(entered_id)
        if profile:
            st.session_state["retrieved_profile"] = profile
            st.success("Your profile was retrieved successfully!")
        else:
            st.session_state["retrieved_profile"] = None
            st.error("Profile not found. Please check your Profile ID.")

# =====================================
# DISPLAY RETRIEVED PROFILE
# =====================================

profile = st.session_state.get("retrieved_profile")

if profile:
    st.divider()

    with st.container(border=True, key="saved_assessment_card"):
        st.subheader("📋 Your Saved Assessment")
        st.info(f"Profile ID: {profile['profile_id']}")

        col1, col2 = st.columns(2)
        with col1:
            st.write("**Name:**", profile["name"] or "Not provided")
            st.write("**Education Level:**", profile["education_level"])
            st.write("**Degree / Stream:**", profile["degree_or_stream"] or "Not provided")
            st.write("**Academic Year:**", profile["academic_year"] or "Not provided")

        with col2:
            st.write("**Interests:**", profile["interests"] or "Not provided")
            st.write("**Skills:**", profile["skills"] or "Not provided")
            st.write("**Weekly Study Hours:**", profile["study_hours"])

        st.caption(f"Profile created: {profile['created_at']}")

    profile_key = profile["profile_id"]

    education_options = [
        "School Student (Class 8–10)",
        "Higher Secondary Student (Class 11–12)",
        "Diploma Student",
        "Undergraduate Student",
        "Postgraduate Student",
        "Graduate",
        "Career Explorer"
    ]

    degree_options = [
        "Science", "Commerce", "Arts / Humanities", "Vocational",
        "Diploma in Computer Engineering", "Diploma in Information Technology",
        "Diploma in Mechanical Engineering", "Diploma in Civil Engineering",
        "BSc", "BCom", "BA", "BCA", "BBA", "BE", "BTech", "BSc AIML",
        "MSc", "MCom", "MA", "MCA", "MBA", "MTech", "Other", "Not decided"
    ]

    academic_options = [
        "Class 8", "Class 9", "Class 10", "Class 11", "Class 12",
        "First Year", "Second Year", "Third Year", "Fourth Year", "Other", "Completed"
    ]

    study_hour_options = [
        "Less than 3 hours", "3–5 hours", "6–10 hours", "11–15 hours", "More than 15 hours"
    ]

    current_education = profile["education_level"] or ""
    current_degree = profile["degree_or_stream"] or ""
    current_year = profile["academic_year"] or ""
    current_hours = profile["study_hours"] or ""

    if current_education and current_education not in education_options:
        education_options.append(current_education)
    if current_degree and current_degree not in degree_options:
        degree_options.append(current_degree)
    if current_year and current_year not in academic_options:
        academic_options.append(current_year)
    if current_hours and current_hours not in study_hour_options:
        study_hour_options.append(current_hours)

    with st.container(border=True, key="edit_profile_card"):
        st.subheader("✏️ Edit Your Profile")
        st.write("Update your details below and save your changes.")

        with st.form("edit_profile_form"):
            edited_name = st.text_input("Name", value=profile["name"] or "", key=f"name_{profile_key}")
            edited_education = st.selectbox(
                "Education Level",
                options=education_options,
                index=education_options.index(current_education) if current_education in education_options else 0,
                key=f"education_{profile_key}"
            )
            edited_degree = st.selectbox(
                "Degree / Stream",
                options=degree_options,
                index=degree_options.index(current_degree) if current_degree in degree_options else 0,
                key=f"degree_{profile_key}"
            )
            edited_year = st.selectbox(
                "Academic Year",
                options=academic_options,
                index=academic_options.index(current_year) if current_year in academic_options else 0,
                key=f"year_{profile_key}"
            )
            edited_interests = st.text_area("Interests (separate multiple interests with commas)", value=profile["interests"] or "", key=f"interests_{profile_key}")
            edited_skills = st.text_area("Skills (separate multiple skills with commas)", value=profile["skills"] or "", key=f"skills_{profile_key}")
            edited_hours = st.selectbox(
                "Weekly Study Hours",
                options=study_hour_options,
                index=study_hour_options.index(current_hours) if current_hours in study_hour_options else 0,
                key=f"hours_{profile_key}"
            )
            update_button = st.form_submit_button("💾 Update My Profile", type="primary", key="update_profile_button")

    if update_button:
        updated_profile = {
            "name": edited_name.strip(),
            "education_level": edited_education,
            "degree_or_stream": edited_degree,
            "academic_year": edited_year,
            "interests": [item.strip() for item in edited_interests.split(",") if item.strip()],
            "skills": [item.strip() for item in edited_skills.split(",") if item.strip()],
            "study_hours": edited_hours
        }

        success = update_profile(profile["profile_id"], updated_profile)
        if success:
            st.session_state["retrieved_profile"] = get_profile(profile["profile_id"])
            st.success("✅ Your profile has been updated successfully!")
            st.info("Your updated information is now saved. Your Profile ID remains the same.")
        else:
            st.error("❌ Unable to update the profile. Please try again.")