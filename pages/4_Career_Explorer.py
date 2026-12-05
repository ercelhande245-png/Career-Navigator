import streamlit as st
import json
import html
import re
from pathlib import Path
from difflib import SequenceMatcher
import sys
sys.path.append(str(Path(__file__).resolve().parent.parent))
from modules.character_guide import apply_castle_background, render_character_guide, render_sidebar

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Career Explorer |  Career Navigator",
    page_icon="🔍",
    layout="wide"
)

# --------------------------------------------------
# FILE PATHS
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "careers.json"
CSS_PATH = BASE_DIR / "assets" / "style.css"


# --------------------------------------------------
# LOAD GLOBAL CSS
# --------------------------------------------------

if CSS_PATH.exists():
    st.markdown(f"<style>{CSS_PATH.read_text(encoding='utf-8')}</style>", unsafe_allow_html=True)
apply_castle_background("bg_career_explorer.jpg")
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
.st-key-career_search_area,
div[class*="st-key-career_card_"],
.st-key-degree_search_area,
div[class*="st-key-course_card_"],
[class*="st-key-college_card_"],
.st-key-college_hero,
.st-key-saved_assessment_card,
.st-key-edit_profile_card {
    background: linear-gradient(105deg, rgba(255,255,255,0.94) 0%, rgba(240,236,255,0.88) 62%, rgba(196,188,248,0.72) 100%) !important;
    border: 1px solid rgba(255, 255, 255, 0.65) !important;
    border-radius: 18px !important;
    padding: 18px 22px !important;
    margin-bottom: 16px !important;
    backdrop-filter: blur(10px) !important;
    box-shadow: 0 10px 30px rgba(5, 8, 24, 0.38), inset 0 0 18px rgba(255, 255, 255, 0.25) !important;
}

.st-key-career_search_area *,
div[class*="st-key-career_card_"] h1,
div[class*="st-key-career_card_"] h2,
div[class*="st-key-career_card_"] h3,
div[class*="st-key-career_card_"] h4,
div[class*="st-key-career_card_"] p,
div[class*="st-key-career_card_"] li,
.st-key-degree_search_area *,
div[class*="st-key-course_card_"] h1,
div[class*="st-key-course_card_"] h2,
div[class*="st-key-course_card_"] h3,
div[class*="st-key-course_card_"] h4,
div[class*="st-key-course_card_"] p,
div[class*="st-key-course_card_"] li,
[class*="st-key-college_card_"] h1,
[class*="st-key-college_card_"] h2,
[class*="st-key-college_card_"] h3,
[class*="st-key-college_card_"] p,
[class*="st-key-college_card_"] li,
.st-key-college_hero h1,
.st-key-college_hero p,
.st-key-saved_assessment_card h2,
.st-key-saved_assessment_card h3,
.st-key-saved_assessment_card p,
.st-key-edit_profile_card h2,
.st-key-edit_profile_card h3,
.st-key-edit_profile_card label,
.st-key-edit_profile_card p {
    color: #1a2448 !important;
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
</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# CAREER EXPLORER DESIGN
# --------------------------------------------------

st.markdown("""
<style>

/* PAGE BACKGROUND */



/* MAIN TITLE */

.main h1 {
    color: #17264a !important;
    font-weight: 800 !important;
    font-size: 35px !important;
}

/* HERO SECTION */

.st-key-career_explorer_hero {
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
    margin: 12px 0 28px 0;
}

.hero-label {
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

.st-key-career_explorer_hero h2 {
    color: #ffffff !important;
    font-size: 32px !important;
    font-weight: 800 !important;
    margin: 18px 0 10px 0;
}

.st-key-career_explorer_hero p {
    color: #e5eaff !important;
    font-size: 16px;
    line-height: 1.75;
    max-width: 780px;
}

/* SECTION HEADINGS */

.main h2, .main h3 {
    color: #20345e !important;
    font-weight: 750 !important;
}

.main h3 {
    border-left: 4px solid #7662e8;
    padding-left: 12px;
}

/* SEARCH AREA */

.st-key-career_search_area {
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

/* CAREER CARDS */

div[class*="st-key-career_card_"] {
    border-radius: 19px !important;
    border: 1px solid #d9e0f0 !important;
    padding: 20px 22px !important;
    margin-bottom: 22px;
    box-shadow: 0 7px 20px rgba(37, 54, 94, 0.07);
    transition: all 0.2s ease;
}

div[class*="st-key-career_card_"]:nth-of-type(4n+1) {
    background: linear-gradient(135deg, #ffffff, #eef2ff) !important;
}

div[class*="st-key-career_card_"]:nth-of-type(4n+2) {
    background: linear-gradient(135deg, #ffffff, #eaf8ff) !important;
}

div[class*="st-key-career_card_"]:nth-of-type(4n+3) {
    background: linear-gradient(135deg, #ffffff, #f5efff) !important;
}

div[class*="st-key-career_card_"]:nth-of-type(4n+4) {
    background: linear-gradient(135deg, #ffffff, #eaf8f3) !important;
}

.career-category {
    display: inline-block;
    background: #e6eaff;
    color: #4056ae !important;
    border: 1px solid #cdd6ff;
    border-radius: 20px;
    padding: 5px 11px;
    font-size: 12px;
    font-weight: 750;
    margin: 3px 5px 10px 0;
}

.career-id {
    color: #64718b !important;
    font-size: 12px;
    font-weight: 600;
}

.career-description {
    color: #35445f !important;
    font-size: 15px;
    line-height: 1.75;
    margin: 8px 0 17px 0;
}

/* SKILLS */

.skills-heading {
    color: #263a65 !important;
    font-size: 15px;
    font-weight: 800;
    margin-bottom: 9px;
}

.skill-tag {
    display: inline-block;
    background: linear-gradient(135deg, #e6eaff, #e8e4ff);
    color: #3d438e !important;
    border: 1px solid #cdd0ff;
    padding: 7px 12px;
    margin: 4px 5px 4px 0;
    border-radius: 18px;
    font-size: 12px;
    font-weight: 700;
}

/* EXPANDERS */

div[data-testid="stExpander"] {
    background: rgba(255,255,255,0.88) !important;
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

/* DETAIL HEADINGS */

.detail-heading {
    color: #354c91 !important;
    font-size: 17px;
    font-weight: 800;
    margin: 20px 0 8px 0;
}

/* SALARY METRICS */

div[data-testid="stMetric"] {
    background: linear-gradient(135deg, #edf2ff, #f2edff);
    border: 1px solid #d6ddff;
    border-radius: 13px;
    padding: 13px;
}

div[data-testid="stMetricLabel"] {
    color: #45577f !important;
    font-weight: 700 !important;
}

div[data-testid="stMetricValue"] {
    color: #493eb0 !important;
    font-weight: 850 !important;
}

/* INFORMATION NOTES */

.info-note {
    background: #edf3ff;
    border-left: 4px solid #5576dc;
    border-radius: 9px;
    padding: 12px 15px;
    color: #354765 !important;
    font-size: 13px;
    line-height: 1.65;
    margin: 10px 0;
}

.demand-note {
    background: #e8f7f2;
    border-left: 4px solid #1b9a79;
    border-radius: 9px;
    padding: 13px 15px;
    color: #285b4e !important;
    font-size: 14px;
    line-height: 1.7;
    margin: 10px 0;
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
    .st-key-career_explorer_hero {
        padding: 26px 20px;
    }

    .st-key-career_explorer_hero h2 {
        font-size: 25px !important;
    }

    .main h1 {
        font-size: 29px !important;
    }

    div[class*="st-key-career_card_"] {
        padding: 15px !important;
    }
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# HELPER FUNCTIONS
# --------------------------------------------------

def safe_text(value):
    """Safely display text inside HTML."""
    return html.escape(str(value))


def normalize_search_text(value):
    """Normalize text for reliable phrase and token comparisons."""
    value = str(value).casefold()
    return re.sub(r"[^a-z0-9]+", " ", value).strip()


def collect_search_values(value):
    """Collect non-empty strings from nested lists and dictionaries."""
    results = []

    if isinstance(value, str):
        if value.strip():
            results.append(value.strip())
    elif isinstance(value, list):
        for item in value:
            results.extend(collect_search_values(item))
    elif isinstance(value, dict):
        for item in value.values():
            results.extend(collect_search_values(item))

    return results


def normalize_category_key(category):
    """Normalize category spelling, punctuation and '&'/'and' variants."""
    value = str(category).casefold().strip().replace("&", "and")
    return re.sub(r"[^a-z0-9]", "", value)


CATEGORY_STANDARD_NAMES = {
    "agriculture": "Agriculture & Food Systems",
    "agricultureandfoodsystems": "Agriculture & Food Systems",
    "artificialintelligence": "Artificial Intelligence",
    "artsdesignandmedia": "Arts, Design & Media",
    "businessandmanagement": "Business & Management",
    "businessmanagement": "Business & Management",
    "cybersecurity": "Cybersecurity",
    "dataandanalytics": "Data & Analytics",
    "dataanalytics": "Data & Analytics",
    "designandcreativity": "Design & Creativity",
    "designcreativity": "Design & Creativity",
    "education": "Education & Research",
    "educationandresearch": "Education & Research",
    "engineering": "Engineering",
    "financeandbanking": "Finance & Banking",
    "financebanking": "Finance & Banking",
    "healthcareandmedicine": "Healthcare & Medicine",
    "hospitalityandtourism": "Hospitality & Tourism",
    "lawandpublicservice": "Law & Public Service",
    "lawandpublicservices": "Law & Public Service",
    "lawpublicservice": "Law & Public Service",
    "lawpublicservices": "Law & Public Service",
    "marketingandmedia": "Marketing & Media",
    "mediaandmarketing": "Marketing & Media",
    "scienceandenvironment": "Science & Environment",
    "sportsandfitness": "Sports & Fitness",
    "technology": "Technology",
}


# Journalist is primarily a media profession. Design & Creativity remains
# a valid related field because visual and digital storytelling can overlap.
PRIMARY_CATEGORY_OVERRIDES = {
    "C025": "Marketing & Media",  # Journalist
}

# Keep journalism-related careers out of Design & Creativity as a category
# association; their media connection is represented under Marketing & Media.
RELATED_CATEGORY_OVERRIDES = {
    "C025": ["Marketing & Media"],  # Journalist
    "C098": ["Marketing & Media"],  # Sports Journalist
}


def canonical_category_name(category):
    """Return one consistent display name for a category."""
    if not category:
        return "Other"
    original = str(category).strip()
    key = normalize_category_key(original)
    return CATEGORY_STANDARD_NAMES.get(key, original)


def get_primary_category(career):
    """Return the main category, not a secondary association."""
    career_id = str(career.get("career_id", ""))
    if career_id in PRIMARY_CATEGORY_OVERRIDES:
        return PRIMARY_CATEGORY_OVERRIDES[career_id]
    return canonical_category_name(career.get("category", "Other"))


def get_career_categories(career):
    """Return primary category first, followed by distinct related fields."""
    primary = get_primary_category(career)
    career_id = str(career.get("career_id", ""))
    raw_related = RELATED_CATEGORY_OVERRIDES.get(
        career_id,
        career.get("categories", [])
    )

    if isinstance(raw_related, str):
        raw_related = [raw_related]
    if not isinstance(raw_related, list):
        raw_related = []

    related = []
    seen = {normalize_category_key(primary)}

    for item in raw_related:
        name = canonical_category_name(item)
        key = normalize_category_key(name)
        if name != "Other" and key not in seen:
            related.append(name)
            seen.add(key)

    return [primary] + sorted(related, key=str.casefold)


def _word_matches(query_word, candidate_word, allow_fuzzy=False):
    """Match exact words, useful prefixes, or conservative same-start typos."""
    if query_word == candidate_word:
        return True

    if len(query_word) >= 4 and candidate_word.startswith(query_word):
        return True

    # Fuzzy matching is restricted to career names/aliases, and requires
    # the same first character. This prevents 'actor' matching 'factors'.
    if allow_fuzzy and len(query_word) >= 5 and candidate_word:
        if query_word[0] != candidate_word[0]:
            return False
        return SequenceMatcher(None, query_word, candidate_word).ratio() >= 0.90

    return False


def career_matches_search(career, search_query):
    """Search one meaningful career field at a time; avoid cross-field matches."""
    query = normalize_search_text(search_query)
    if not query:
        return True

    query_words = query.split()

    identity_values = [career.get("career_name", "")]
    identity_values.extend(collect_search_values(career.get("aliases", [])))

    supporting_values = []
    supporting_values.extend(collect_search_values(career.get("search_terms", [])))
    supporting_values.extend(collect_search_values(career.get("required_skills", [])))
    supporting_values.append(get_primary_category(career))
    supporting_values.extend(collect_search_values(career.get("categories", [])))

    # Full phrase matches are strongest and prevent words from unrelated
    # fields being combined to create a false result.
    if len(query_words) > 1:
        for value in identity_values + supporting_values:
            normalized_value = normalize_search_text(value)
            padded_value = f" {normalized_value} "
            if f" {query} " in padded_value:
                return True

    # Multi-word queries must match within one career name, alias, search
    # term or skill phrase. They cannot borrow one word from each field.
    if len(query_words) > 1:
        for value in identity_values:
            value_words = normalize_search_text(value).split()
            if all(
                any(_word_matches(qw, word, allow_fuzzy=True) for word in value_words)
                for qw in query_words
            ):
                return True

        for value in supporting_values:
            value_words = normalize_search_text(value).split()
            if all(
                any(_word_matches(qw, word, allow_fuzzy=False) for word in value_words)
                for qw in query_words
            ):
                return True
        return False

    query_word = query_words[0]

    # Short terms such as AI, ML, IT, UX and law require exact matches.
    if len(query_word) <= 3:
        return any(
            query_word in normalize_search_text(value).split()
            for value in identity_values + supporting_values
        )

    # Fuzzy tolerance applies only to career names and aliases, never to
    # arbitrary skill/category words. This avoids actor -> factors.
    for value in identity_values:
        for word in normalize_search_text(value).split():
            if _word_matches(query_word, word, allow_fuzzy=True):
                return True

    for value in supporting_values:
        for word in normalize_search_text(value).split():
            if _word_matches(query_word, word, allow_fuzzy=False):
                return True

    return False

# --------------------------------------------------
# LOAD CAREER DATA
# --------------------------------------------------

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
    st.error("There is an error in careers.json. Please check its JSON format.")
    st.stop()

except ValueError as error:
    st.error(str(error))
    st.stop()


# --------------------------------------------------
# SIDEBAR NAVIGATION
# --------------------------------------------------

render_sidebar()

# --------------------------------------------------
# PAGE HEADER
# --------------------------------------------------

hero_l, hero_r = st.columns([1.3, 1.1], vertical_alignment="center")
with hero_l:
    st.html("""
    <div class="page-hero-box">
        <div class="page-hero-pill">✦ EXPLORE YOUR POSSIBILITIES</div>
        <h1>Career <span>Explorer</span></h1>
        <p>Step through any portal to explore career paths, required skills, education routes, and real-world roles—no assessment needed.</p>
    </div>
    """)
with hero_r:
    render_character_guide("zane", message="Step into any career portal below to inspect skills, salaries, and growth paths! 🔮", hero_mode=True, small_hero=True)
st.divider()


# --------------------------------------------------
# SEARCH AND FILTER
# --------------------------------------------------

st.subheader("🔎 Find Your Career")

with st.container(key="career_search_area"):

    col1, col2 = st.columns([2, 1])

    with col1:
        search_query = st.text_input(
            "Search careers",
            placeholder="Try Data Analyst, Python, AI, communication..."
        )

    with col2:

        all_categories = set()

        for career in careers:
            all_categories.update(
                get_career_categories(career)
            )

        categories = sorted(all_categories)

        selected_category = st.selectbox(
            "Career category",
            ["All Categories"] + categories
        )


# --------------------------------------------------
# FILTER CAREERS - FLEXIBLE SEARCH
# --------------------------------------------------

filtered_careers = []

for career in careers:
    if not career_matches_search(career, search_query):
        continue

    primary_category = get_primary_category(career)
    all_career_categories = get_career_categories(career)

    matches_category = (
        selected_category == "All Categories"
        or selected_category in all_career_categories
    )

    if matches_category:
        filtered_careers.append(career)

# For a selected category, show careers whose MAIN field matches first.
# Secondary-category matches remain available, but are clearly lower priority.
if selected_category != "All Categories":
    filtered_careers.sort(
        key=lambda item: (
            get_primary_category(item) != selected_category,
            str(item.get("career_name", "")).casefold()
        )
    )
elif search_query.strip():
    # Keep exact career-name matches ahead of broader skill/alias matches.
    normalized_query = normalize_search_text(search_query)
    filtered_careers.sort(
        key=lambda item: (
            normalize_search_text(item.get("career_name", "")) != normalized_query,
            not normalize_search_text(item.get("career_name", "")).startswith(normalized_query),
            str(item.get("career_name", "")).casefold()
        )
    )

primary_count = sum(
    1 for item in filtered_careers
    if selected_category == "All Categories"
    or get_primary_category(item) == selected_category
)
related_count = len(filtered_careers) - primary_count

if selected_category == "All Categories":
    result_label = f"Showing {len(filtered_careers)} of {len(careers)} careers"
else:
    result_label = (
        f"Showing {len(filtered_careers)} careers: "
        f"{primary_count} in {safe_text(selected_category)} as their primary field"
    )
    if related_count:
        result_label += f" and {related_count} with it as a related field"

st.markdown(
    f'<div class="result-count">{result_label}</div>',
    unsafe_allow_html=True
)


# --------------------------------------------------
# CAREER CARDS
# --------------------------------------------------

if not filtered_careers:

    st.warning(
        "No careers found. Try another search term or select a different category."
    )

else:

    for index, career in enumerate(filtered_careers):

        career_name = career.get("career_name", "Career")
        career_categories = get_career_categories(career)
        career_id = career.get("career_id", "Not available")
        description = career.get("description", "No description available.")

        with st.container(border=True, key=f"career_card_{index}"):

            st.markdown(
                f"### {safe_text(career_name)}"
            )

            category_html = ""
            primary_category = get_primary_category(career)

            category_html += (
                f'<span class="career-category">'
                f'📂 Primary: {safe_text(primary_category)}</span>'
            )

            for category_name in career_categories:
                if category_name == primary_category:
                    continue
                category_html += (
                    f'<span class="career-category">'
                    f'Related: {safe_text(category_name)}</span>'
                )

            category_html += (
                f'<span class="career-id">'
                f'Career ID: {safe_text(career_id)}</span>'
            )

            st.markdown(
                category_html,
                unsafe_allow_html=True
            )

            st.markdown(
                f'<div class="career-description">'
                f'{safe_text(description)}</div>',
                unsafe_allow_html=True
            )

            st.markdown(
                '<div class="skills-heading">🧠 Important Skills</div>',
                unsafe_allow_html=True
            )

            skills = career.get("required_skills", [])

            if skills:

                skill_html = ""

                for skill in skills:
                    skill_html += (
                        f'<span class="skill-tag">'
                        f'{safe_text(skill)}</span>'
                    )

                st.markdown(
                    skill_html,
                    unsafe_allow_html=True
                )

            else:
                st.caption("Skills information is not available.")

            # --------------------------------------------------
            # CAREER DETAILS
            # --------------------------------------------------

            with st.expander("Explore Full Career Details  ↓"):

                # EDUCATION

                st.markdown(
                    '<div class="detail-heading">🎓 Educational Paths</div>',
                    unsafe_allow_html=True
                )

                education_paths = career.get("education_paths", [])

                if education_paths:

                    for course in education_paths:

                        duration = career.get(
                            "education_duration", {}
                        ).get(
                            course,
                            "Duration varies by institution."
                        )

                        st.markdown(
                            f"- **{course}:** {duration}"
                        )

                else:
                    st.write("Educational path information is not available.")

                # RESPONSIBILITIES

                st.markdown(
                    '<div class="detail-heading">💼 Job Responsibilities</div>',
                    unsafe_allow_html=True
                )

                responsibilities = career.get(
                    "job_responsibilities", []
                )

                if responsibilities:

                    for responsibility in responsibilities:
                        st.markdown(f"- {responsibility}")

                else:
                    st.write("Responsibility information is not available.")

                # CAREER PROGRESSION

                st.markdown(
                    '<div class="detail-heading">📈 Career Progression</div>',
                    unsafe_allow_html=True
                )

                progression = career.get("career_progression", [])

                if progression:
                    st.write(" → ".join(progression))
                else:
                    st.write("Career progression information is not available.")

                # LEARNING DIRECTION

                st.markdown(
                    '<div class="detail-heading">📚 Learning Direction</div>',
                    unsafe_allow_html=True
                )

                learning_direction = career.get(
                    "learning_direction", []
                )

                if learning_direction:

                    for direction in learning_direction:
                        st.markdown(f"- {direction}")

                else:
                    st.write("Learning direction is not available.")

                # PRACTICAL PROJECTS

                st.markdown(
                    '<div class="detail-heading">🚀 Practical Projects</div>',
                    unsafe_allow_html=True
                )

                practical_projects = career.get(
                    "practical_projects", []
                )

                if practical_projects:

                    for project in practical_projects:
                        st.markdown(f"- {project}")

                else:
                    st.write("Practical project suggestions are not available.")

                # CERTIFICATIONS

                st.markdown(
                    '<div class="detail-heading">🏅 Suggested Certifications</div>',
                    unsafe_allow_html=True
                )

                certifications = career.get("certifications", [])

                if certifications:

                    for certification in certifications:
                        st.markdown(f"- {certification}")

                else:
                    st.write("Certification information is not available.")

                # SALARY

                st.markdown(
                    '<div class="detail-heading">💰 Indicative Salary in India</div>',
                    unsafe_allow_html=True
                )

                salary = career.get("salary_india", {})

                if salary:

                    st.markdown(
                        """
                        <div class="info-note">
                        These are indicative annual salary estimates in LPA.
                        Actual salaries vary by experience, location,
                        employer, qualifications and role.
                        </div>
                        """,
                        unsafe_allow_html=True
                    )

                    salary_col1, salary_col2, salary_col3 = st.columns(3)

                    with salary_col1:
                        st.metric(
                            "Fresher",
                            f"₹{salary.get('fresher', 'N/A')} LPA"
                        )

                    with salary_col2:
                        st.metric(
                            "Mid-level",
                            f"₹{salary.get('mid_level', 'N/A')} LPA"
                        )

                    with salary_col3:
                        st.metric(
                            "Experienced",
                            f"₹{salary.get('experienced', 'N/A')} LPA"
                        )

                else:
                    st.write("Salary information is not available.")

                # CAREER DEMAND

                st.markdown(
                    '<div class="detail-heading">📊 Career Demand</div>',
                    unsafe_allow_html=True
                )

                demand_level = career.get(
                    "demand_level",
                    "Not available"
                )

                demand_note = career.get(
                    "demand_note",
                    "No additional information available."
                )

                st.markdown(
                    f"**Demand indicator:** {safe_text(demand_level)}"
                )

                st.markdown(
                    f'<div class="demand-note">'
                    f'{safe_text(demand_note)}</div>',
                    unsafe_allow_html=True
                )

                # EXAMPLE EMPLOYERS

                st.markdown(
                    '<div class="detail-heading">🏢 Example Employers</div>',
                    unsafe_allow_html=True
                )

                employers = career.get("example_employers", [])

                if employers:
                    st.write(", ".join(employers))
                else:
                    st.write("Employer examples are not available.")

                # ADDITIONAL LEARNING TIME

                st.markdown(
                    '<div class="detail-heading">🧭 Additional Learning Time</div>',
                    unsafe_allow_html=True
                )

                additional_learning_time = career.get(
                    "additional_learning_time",
                    "Not available"
                )

                st.write(additional_learning_time)


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.markdown(
    """
    <div class="footer-text">
        🎯 Career Navigator |
        Explore careers and make informed educational decisions.
    </div>
    """,
    unsafe_allow_html=True
)