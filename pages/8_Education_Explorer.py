import streamlit as st
import json
import html
import re
from pathlib import Path
from collections import defaultdict
import sys
sys.path.append(str(Path(__file__).resolve().parent.parent))
from modules.character_guide import apply_castle_background, render_character_guide, render_sidebar

# =====================================
# PAGE CONFIGURATION
# =====================================

st.set_page_config(
    page_title="Education Explorer | Career Navigator",
    page_icon="🎓",
    layout="wide"
)

BASE_DIR = Path(__file__).resolve().parent.parent
CAREERS_FILE = BASE_DIR / "data" / "careers.json"
COLLEGES_FILE = BASE_DIR / "data" / "colleges.json"
CSS_FILE = BASE_DIR / "assets" / "style.css"

# =====================================
# GLOBAL + PAGE CSS
# =====================================

if CSS_FILE.exists():
    st.markdown(f"<style>{CSS_FILE.read_text(encoding='utf-8')}</style>", unsafe_allow_html=True)
apply_castle_background("bg_education_explorer.jpg")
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

st.markdown("""
<style>

.main h1 { color:#17264a !important; font-size:35px !important; font-weight:800 !important; }
.main h2,.main h3 { color:#20345e !important; font-weight:750 !important; }
.main h3 { border-left:4px solid #7662e8; padding-left:12px; }
.main p,.main li { color:#35445f; line-height:1.7; }

.st-key-education_hero {
    background:radial-gradient(circle at 85% 15%,rgba(153,137,255,.35),transparent 32%),
    radial-gradient(circle at 10% 100%,rgba(56,189,248,.18),transparent 30%),
    linear-gradient(115deg,#17264c,#304b91 60%,#59449b);
    padding:35px 38px; border-radius:22px; border:1px solid rgba(160,174,255,.35);
    box-shadow:0 12px 30px rgba(35,51,105,.16); margin:12px 0 22px;
}
.education-hero-label {
    display:inline-block; background:rgba(255,255,255,.13); border:1px solid rgba(255,255,255,.25);
    color:#e3e7ff !important; padding:7px 13px; border-radius:20px; font-size:12px;
    font-weight:750; letter-spacing:1px;
}
.st-key-education_hero h2 { color:#fff !important; font-size:31px !important; font-weight:800 !important; margin:18px 0 10px; }
.st-key-education_hero p { color:#e5eaff !important; font-size:16px; line-height:1.75; max-width:780px; }

.stTabs [data-baseweb="tab-list"] { gap:10px; }
.stTabs [data-baseweb="tab"] { background:#fff; border-radius:10px 10px 0 0; padding:12px 20px; color:#304675; font-weight:750; }
.stTabs [aria-selected="true"] { color:#59449b !important; border-bottom:3px solid #7662e8 !important; }

.st-key-degree_search_area {
    background:linear-gradient(135deg,#fff,#f3f5ff); border:1px solid #dce3f4; border-radius:17px;
    padding:20px 22px; box-shadow:0 5px 16px rgba(42,60,105,.05); margin-bottom:18px;
}
.stTextInput label,.stSelectbox label { color:#293b60 !important; font-weight:700 !important; }
.stTextInput input,.stSelectbox div[data-baseweb="select"] { background:#fff !important; color:#263653 !important; border-radius:10px !important; }

.result-count {
    display:inline-block; padding:9px 15px; margin:8px 0 18px; background:#e4eaff;
    border:1px solid #cbd5ff; border-radius:10px; color:#304b9b !important; font-weight:750; font-size:14px;
}
div[class*="st-key-course_card_"] {
    background:#fff !important; border-radius:19px !important; border:1px solid #d9e0f0 !important;
    padding:20px 22px !important; margin-bottom:22px; box-shadow:0 7px 20px rgba(37,54,94,.07);
}
.course-badge { display:inline-block; background:#e6eaff; color:#4056ae !important; border:1px solid #cdd6ff; border-radius:20px; padding:6px 12px; font-size:12px; font-weight:750; margin:5px 5px 10px 0; }
.relevance-badge { display:inline-block; background:#e8f5ed; color:#21633b !important; border:1px solid #c7e6d1; border-radius:20px; padding:6px 12px; font-size:12px; font-weight:750; margin:5px 5px 10px 0; }
.duration-box { background:linear-gradient(135deg,#e9f3ff,#f0edff); border:1px solid #d4ddff; border-radius:12px; padding:13px 16px; margin:10px 0 14px; color:#344879 !important; }
.duration-heading { color:#344879 !important; font-size:13px; font-weight:800; margin-bottom:7px; }
div[data-testid="stExpander"] { background:rgba(255,255,255,.9) !important; border:1px solid #d9e1f0 !important; border-radius:13px !important; margin-top:12px; }
div[data-testid="stExpander"] summary { color:#304675 !important; font-weight:750 !important; }
div[data-testid="stExpander"] p,div[data-testid="stExpander"] li { color:#35435c !important; line-height:1.7; }
.related-career { background:#f0f3ff; border:1px solid #dce2ff; border-radius:10px; padding:12px 14px; margin:8px 0; color:#35436a !important; }
.related-career-name { color:#354b98 !important; font-weight:800; font-size:14px; }
.related-career-category { color:#596984 !important; font-size:12px; margin-top:4px; }

.guidance-card { box-sizing:border-box; height:100%; min-height:190px; padding:22px; border-radius:16px; border:1px solid #dce3f2; box-shadow:0 6px 18px rgba(37,54,94,.06); }
.guidance-card h4 { color:#263c70 !important; font-size:17px; font-weight:800; margin:0 0 12px; }
.guidance-card p { color:#45536d !important; font-size:14px; line-height:1.75; margin:0; }
.guidance-one { background:linear-gradient(135deg,#fff,#eaf0ff); }
.guidance-two { background:linear-gradient(135deg,#fff,#e9f8ff); }
.guidance-three { background:linear-gradient(135deg,#fff,#f3edff); }

.st-key-college_hero { background:linear-gradient(115deg,#172d59 0%,#2854a6 55%,#6846a8 100%); border-radius:20px; padding:30px 35px; margin-bottom:25px; }
.st-key-college_hero h1 { color:#fff !important; font-size:35px !important; font-weight:800 !important; margin-bottom:8px !important; }
.st-key-college_hero p { color:#e8edff !important; font-size:15px !important; }
.hero-tag { display:inline-block; color:#fff; background:rgba(255,255,255,.16); border:1px solid rgba(255,255,255,.25); border-radius:20px; padding:6px 13px; font-size:11px; font-weight:800; letter-spacing:1px; margin-bottom:12px; }

[class*="st-key-college_card_"] { background:#fff !important; border:1px solid #dce5f3 !important; border-radius:17px !important; padding:20px 22px !important; margin-bottom:16px !important; box-shadow:0 4px 14px rgba(32,58,105,.045) !important; transition:.2s ease !important; }
[class*="st-key-college_card_"]:hover { border-color:#9b79ed !important; box-shadow:0 7px 22px rgba(104,70,168,.15) !important; }
.college-name { color:#172d59; font-size:21px; font-weight:800; margin:12px 0 5px; }
.college-location { color:#65748b; font-size:13px; margin-bottom:12px; }
.college-type { display:inline-block; background:#f0eaff; color:#6846a8; border:1px solid #dfd2ff; border-radius:20px; padding:5px 11px; font-size:11px; font-weight:800; }
.college-section-title { color:#20375f; font-size:14px; font-weight:800; margin:15px 0 5px; }
.college-detail { color:#52627a; font-size:13px; line-height:1.6; }
.college-note { background:#edf4ff; border-left:4px solid #4778d0; border-radius:8px; padding:11px 14px; margin:15px 0 17px; color:#294a7c; font-size:12px; font-weight:600; }
[data-testid="stLinkButton"] { width:100%; }
[data-testid="stLinkButton"] a { width:100%; min-height:48px; display:flex; align-items:center; justify-content:center; background:linear-gradient(100deg,#2854a6,#6745a8) !important; border:none !important; border-radius:10px !important; padding:12px 16px !important; text-decoration:none !important; box-shadow:0 4px 12px rgba(65,76,160,.18) !important; }
[data-testid="stLinkButton"] a,[data-testid="stLinkButton"] a p,[data-testid="stLinkButton"] a span { color:#fff !important; font-weight:800 !important; font-size:15px !important; opacity:1 !important; }
.footer-text { color:#52617d !important; font-size:13px; text-align:center; padding:10px; }

@media(max-width:700px) {
 .st-key-education_hero,.st-key-college_hero { padding:26px 20px; }
 .st-key-education_hero h2 { font-size:25px !important; }
 .main h1 { font-size:29px !important; }
 div[class*="st-key-course_card_"] { padding:15px !important; }
 .guidance-card { min-height:auto; }
}
</style>
""", unsafe_allow_html=True)

# =====================================
# SAFE DISPLAY + SEARCH HELPERS
# =====================================

def safe_text(value):
    if value is None or value == "":
        return "Information not available."
    if isinstance(value, list):
        values = [html.escape(str(x)) for x in value if x is not None and str(x).strip()]
        return ", ".join(values) if values else "Information not available."
    return html.escape(str(value))

def get_searchable_text(value):
    if value is None:
        return ""
    if isinstance(value, list):
        return " ".join(str(x) for x in value)
    return str(value)

# =====================================
# CATEGORY NORMALIZATION — ALL DATASET LABELS
# =====================================

CATEGORY_ALIASES = {
    "agriculture": "Agriculture & Food Systems",
    "agriculture and food systems": "Agriculture & Food Systems",
    "agriculture & food systems": "Agriculture & Food Systems",
    "artificial intelligence": "Artificial Intelligence",
    "artificial intelligence & machine learning": "Artificial Intelligence",
    "ai": "Artificial Intelligence",
    "arts design and media": "Arts, Design & Media",
    "arts, design & media": "Arts, Design & Media",
    "business management": "Business & Management",
    "business and management": "Business & Management",
    "business & management": "Business & Management",
    "cybersecurity": "Cybersecurity",
    "cyber security": "Cybersecurity",
    "data analytics": "Data & Analytics",
    "data and analytics": "Data & Analytics",
    "data & analytics": "Data & Analytics",
    "design and creativity": "Design & Creativity",
    "design & creativity": "Design & Creativity",
    "education": "Education & Research",
    "education and research": "Education & Research",
    "education & research": "Education & Research",
    "engineering": "Engineering",
    "finance and banking": "Finance & Banking",
    "finance & banking": "Finance & Banking",
    "healthcare and medicine": "Healthcare & Medicine",
    "healthcare & medicine": "Healthcare & Medicine",
    "hospitality and tourism": "Hospitality & Tourism",
    "hospitality & tourism": "Hospitality & Tourism",
    "law and public service": "Law & Public Services",
    "law & public service": "Law & Public Services",
    "law and public services": "Law & Public Services",
    "law & public services": "Law & Public Services",
    "marketing and media": "Marketing & Media",
    "marketing & media": "Marketing & Media",
    "science and environment": "Science & Environment",
    "science & environment": "Science & Environment",
    "sports and fitness": "Sports & Fitness",
    "sports & fitness": "Sports & Fitness",
    "technology": "Technology",
}

def canonical_category(category):
    if not category:
        return "Other"
    cleaned = " ".join(str(category).strip().split())
    lookup = re.sub(r"\s+", " ", cleaned.lower())
    return CATEGORY_ALIASES.get(lookup, cleaned)

def get_career_categories(career):
    result = set()
    primary = career.get("category")
    if primary:
        result.add(canonical_category(primary))
    extras = career.get("categories", [])
    if isinstance(extras, list):
        result.update(canonical_category(x) for x in extras if x)
    return result or {"Other"}

# =====================================
# COURSE RELEVANCE ENGINE — 17 CATEGORIES
# =====================================

# These are phrase-based subject signals, not broad fragments such as
# "science" or "design". Generic degrees are deliberately ranked lower.
CATEGORY_RELEVANCE = {
    "Agriculture & Food Systems": {
        1: ["agriculture", "agronomy", "horticulture", "agribusiness", "agricultural engineering",
            "food science", "food technology", "soil science", "forestry", "fisheries",
            "dairy science", "animal science", "crop science", "plant science", "geoinformatics"],
        2: ["environmental science", "microbiology", "biotechnology", "statistics",
            "data science", "geography", "food systems", "economics"],
    },
    "Artificial Intelligence": {
        1: ["artificial intelligence", "machine learning", "aiml", "computer science",
            "data science", "robotics", "computational linguistics", "computer engineering",
            "software engineering", "computational mathematics"],
        2: ["computer applications", "information technology", "electronics",
            "mathematics", "statistics", "physics", "linguistics"],
    },
    "Arts, Design & Media": {
        1: ["animation", "design", "journalism", "mass communication", "photography",
            "visual communication", "fine arts", "graphic design", "bjmc", "film studies"],
        2: ["media", "film editing", "multimedia", "communication", "creative arts"],
    },
    "Business & Management": {
        1: ["business administration", "business management", "management", "commerce",
            "human resource", "accounting", "marketing", "finance", "entrepreneurship",
            "supply chain", "agribusiness", "event management", "hotel management", "sports management"],
        2: ["economics", "statistics", "operations research", "industrial engineering",
            "organizational psychology", "organisation psychology"],
    },
    "Cybersecurity": {
        1: ["cybersecurity", "cyber security", "information security", "computer science",
            "computer engineering", "network security", "digital forensics"],
        2: ["information technology", "computer applications", "forensic science", "electronics", "law"],
    },
    "Data & Analytics": {
        1: ["data science", "data analytics", "business analytics", "statistics", "mathematics",
            "computer science", "artificial intelligence", "machine learning", "operations research",
            "data engineering", "geoinformatics", "quantitative", "actuarial", "econometrics"],
        2: ["computer applications", "computer engineering", "information technology",
            "geography", "economics", "financial analytics"],
    },
    "Design & Creativity": {
        1: ["design", "animation", "game design", "game development", "ux", "ui", "graphic",
            "fine arts", "interaction design", "visual communication", "3d art",
            "motion graphics", "photography", "product design", "fashion design"],
        2: ["mass communication", "journalism", "media production", "visual arts",
            "multimedia", "film", "psychology", "human factors"],
    },
    "Education & Research": {
        1: ["education", "teaching", "teacher", "curriculum", "pedagogy",
            "educational research", "instructional design", "science communication"],
        2: ["psychology", "sociology", "statistics", "chemistry", "biology", "biotechnology",
            "microbiology", "english", "journalism", "research", "subject degree"],
    },
    "Engineering": {
        1: ["engineering", "barch", "architecture", "aerospace", "aeronautical",
            "automobile", "automotive", "biomedical", "chemical", "civil", "electrical",
            "electronics", "environmental engineering", "instrumentation", "mechanical",
            "mechatronics", "renewable energy", "robotics"],
        2: ["computer science", "computer engineering", "energy engineering",
            "geoinformatics", "physics", "mathematics"],
    },
    "Finance & Banking": {
        1: ["finance", "banking", "accounting", "commerce", "actuarial", "economics",
            "chartered accountancy", "investment", "financial"],
        2: ["mathematics", "statistics", "business administration", "management", "quantitative"],
    },
    "Healthcare & Medicine": {
        1: ["mbbs", "md", "ms", "nursing", "pharm", "medical", "health", "occupational therapy",
            "physiotherapy", "radiology", "imaging", "speech", "audiology", "nutrition",
            "dietetics", "public health", "veterinary", "life sciences", "biomedical"],
        2: ["microbiology", "biotechnology", "food science", "home science", "statistics",
            "computer science", "information technology", "psychology"],
    },
    "Hospitality & Tourism": {
        1: ["hotel management", "hospitality", "tourism", "culinary", "cookery", "travel",
            "event management", "pilot training", "aviation"],
        2: ["geography", "mass communication", "business management", "sports management"],
    },
    "Law & Public Services": {
        1: ["law", "llb", "llm", "social work", "public policy", "public administration", "criminology"],
        2: ["political science", "sociology", "psychology", "commerce", "economics"],
    },
    "Marketing & Media": {
        1: ["marketing", "journalism", "mass communication", "visual communication",
            "film studies", "film editing", "advertising", "public relations", "digital media", "content"],
        2: ["english", "design", "statistics", "business administration", "commerce", "media"],
    },
    "Science & Environment": {
        1: ["environmental science", "climate science", "ecology", "geology", "hydrology",
            "botany", "zoology", "chemistry", "physics", "microbiology", "biotechnology",
            "food science", "geography", "geoinformatics", "energy studies", "sustainability"],
        2: ["mathematics", "statistics", "life sciences", "forestry", "agriculture", "engineering"],
    },
    "Sports & Fitness": {
        1: ["sports", "exercise science", "physical education", "coaching", "exercise physiology",
            "sports nutrition", "sports psychology", "nutrition"],
        2: ["psychology", "event management", "journalism", "mass communication",
            "data science", "statistics"],
    },
    "Technology": {
        1: ["computer science", "computer engineering", "information technology",
            "computer applications", "software engineering", "artificial intelligence",
            "machine learning", "aiml", "electronics", "robotics", "cybersecurity"],
        2: ["data science", "mathematics", "statistics", "networking", "engineering"],
    },
}

def normalized_phrase_text(value):
    return " " + re.sub(r"[^a-z0-9]+", " ", str(value).lower()).strip() + " "

def phrase_matches(course_text, phrase):
    phrase_text = normalized_phrase_text(phrase)
    return phrase_text.strip() in course_text

def get_course_relevance(course, related_careers, selected_category):
    """
    Relevance ranks:
      1 = Directly relevant
      2 = Strongly related
      3 = Alternative pathway (associated with a primary-category career)
      4 = Indirect pathway (secondary-category association only)

    A broad course such as BSc or BA is not promoted to rank 1 simply
    because a career record lists it as one possible route.
    """
    text = normalized_phrase_text(course)

    if selected_category == "All Fields":
        specialised = [
            "artificial intelligence", "machine learning", "aiml", "data science",
            "computer science", "cybersecurity", "agriculture", "agronomy",
            "horticulture", "food technology", "food science", "soil science",
            "agricultural engineering", "agribusiness", "graphic design",
            "game design", "game development", "animation", "ux design",
            "interaction design", "visual communication", "fine arts",
            "motion graphics", "statistics", "mathematics", "information technology",
            "finance", "accounting", "marketing", "psychology", "medicine",
            "nursing", "pharmacy", "law", "architecture", "engineering",
            "journalism", "mass communication", "tourism", "hospitality",
            "sports science", "physical education", "environmental science"
        ]
        if any(phrase_matches(text, term) for term in specialised):
            return 1, "Specialised educational path"
        broad_professional = [
            "btech", "bachelor of technology", "be", "bachelor of engineering",
            "bsc", "bachelor of science", "bca", "bachelor of computer applications",
            "bba", "bachelor of business administration", "bcom", "bachelor of commerce",
            "bdes", "bachelor of design", "bfa", "bachelor of fine arts",
            "mba", "mca", "mtech", "msc", "mcom", "b ed", "bed"
        ]
        if any(phrase_matches(text, term) for term in broad_professional):
            return 2, "Broad professional pathway"
        if any(phrase_matches(text, term) for term in ["ba", "bachelor of arts", "ma", "master of arts"]):
            return 3, "Alternative educational path"
        return 4, "Other educational pathway"

    rules = CATEGORY_RELEVANCE.get(selected_category)
    if not rules:
        return 4, "Indirect pathway"

    for term in rules[1]:
        if phrase_matches(text, term):
            return 1, "Directly relevant"

    for term in rules[2]:
        if phrase_matches(text, term):
            return 2, "Strongly related"

    primary_match = any(
        item.get("primary_category") == selected_category
        for item in related_careers
    )
    if primary_match:
        return 3, "Alternative pathway"
    return 4, "Indirect pathway"

# =====================================
# DATA LOADERS
# =====================================

@st.cache_data
def load_careers(file_modified_time):
    with open(CAREERS_FILE, "r", encoding="utf-8") as file:
        data = json.load(file)
    if not isinstance(data, list):
        raise ValueError("Career data must be a JSON list.")
    return data

@st.cache_data
def load_colleges(file_modified_time):
    with open(COLLEGES_FILE, "r", encoding="utf-8") as file:
        data = json.load(file)
    if not isinstance(data, list):
        raise ValueError("College data must be a JSON list.")
    return data

try:
    careers = load_careers(CAREERS_FILE.stat().st_mtime_ns)
except FileNotFoundError:
    st.error("Career dataset not found. Please check data/careers.json.")
    st.stop()
except json.JSONDecodeError:
    st.error("There is an error in careers.json. Please check its JSON format.")
    st.stop()
except ValueError as error:
    st.error(str(error))
    st.stop()

try:
    colleges = load_colleges(COLLEGES_FILE.stat().st_mtime_ns)
except FileNotFoundError:
    st.error("College dataset not found. Please check data/colleges.json.")
    st.stop()
except json.JSONDecodeError:
    st.error("There is an error in colleges.json. Please check its JSON format.")
    st.stop()
except ValueError as error:
    st.error(str(error))
    st.stop()

# =====================================
# SIDEBAR NAVIGATION
# =====================================

render_sidebar()

# =====================================
# PAGE HEADER + TABS
# =====================================

hero_l, hero_r = st.columns([1.05, 1.35], vertical_alignment="center")
with hero_l:
    render_character_guide("lyra", message="Compare degrees, course durations, and colleges across India right here in the Great Hall! 🎓", hero_mode=True, small_hero=True)
with hero_r:
    st.html("""
    <div class="page-hero-box">
        <div class="page-hero-pill">✦ PLAN YOUR EDUCATIONAL JOURNEY</div>
        <h1>Education <span>Explorer</span></h1>
        <p>Discover degrees and colleges connected to your career goals. Compare courses, durations, and official websites.</p>
    </div>
    """)


degree_tab, college_tab = st.tabs(["🎓 Degrees & Courses", "🏫 Colleges"])

# =====================================
# TAB 1 — DEGREES & COURSES
# =====================================

with degree_tab:
    st.subheader("Find an Educational Path")
    st.caption("Explore courses, typical programme durations and the careers connected to each educational path.")
    st.info(
        "Course durations are indicative. Actual duration, eligibility and admission requirements "
        "depend on the institution, programme and applicable admission rules."
    )

    # Keep each career's primary category separate from its secondary categories.
    course_data = defaultdict(list)
    for career in careers:
        paths = career.get("education_paths", [])
        durations = career.get("education_duration", {})
        if not isinstance(paths, list):
            continue
        if not isinstance(durations, dict):
            durations = {}

        primary_category = canonical_category(career.get("category", "Other"))
        all_categories = get_career_categories(career)

        for course in paths:
            if not isinstance(course, str) or not course.strip():
                continue
            entry = {
                "career_name": career.get("career_name", "Unknown career"),
                "category": primary_category,
                "categories": sorted(all_categories),
                "primary_category": primary_category,
                "duration": durations.get(course, "Duration varies by institution"),
                "career_id": career.get("career_id", "")
            }
            if entry not in course_data[course]:
                course_data[course].append(entry)

    with st.container(key="degree_search_area"):
        col1, col2 = st.columns([2, 1])
        with col1:
            search_query = st.text_input(
                "Search degrees or courses",
                placeholder="Try BSc, BTech, BCA, BCom...",
                key="education_degree_search"
            )
        with col2:
            available_categories = sorted({
                category
                for career in careers
                for category in get_career_categories(career)
                if category != "Other"
            })
            selected_category = st.selectbox(
                "Career field",
                ["All Fields"] + available_categories,
                key="education_degree_category"
            )

    filtered_courses = []
    query = search_query.strip().casefold()

    for course, related_careers in course_data.items():
        # Course-name search is independent of the relevance rank.
        matches_search = (bool(re.search(rf"\b{re.escape(query)}\b", course.casefold())) if len(query) <= 3 else query in course.casefold()) if query else True

        if selected_category == "All Fields":
            matching_careers = related_careers
        else:
            matching_careers = [
                item for item in related_careers
                if selected_category in item["categories"]
            ]

        if not matches_search or not matching_careers:
            continue

        rank, label = get_course_relevance(course, matching_careers, selected_category)
        primary_count = sum(
            1 for item in matching_careers
            if item["primary_category"] == selected_category
        ) if selected_category != "All Fields" else 0

        filtered_courses.append({
            "course": course,
            "careers": matching_careers,
            "rank": rank,
            "relevance": label,
            "primary_count": primary_count,
            "career_count": len(matching_careers)
        })

    filtered_courses.sort(
        key=lambda item: (
            item["rank"],
            -item["primary_count"],
            -item["career_count"],
            item["course"].casefold()
        )
    )

    st.markdown(
        f'<div class="result-count">Showing {len(filtered_courses)} educational paths</div>',
        unsafe_allow_html=True
    )

    if not filtered_courses:
        st.warning("No matching educational paths found. Try another search term or career field.")
    else:
        for index, course_item in enumerate(filtered_courses):
            course = course_item["course"]
            related_careers = course_item["careers"]
            with st.container(border=True, key=f"course_card_{index}"):
                st.markdown(f"### 🎓 {safe_text(course)}")
                st.markdown(
                    f'<span class="relevance-badge">{safe_text(course_item["relevance"])}</span>'
                    f'<span class="course-badge">{len(related_careers)} related career option(s)</span>',
                    unsafe_allow_html=True
                )

                durations = sorted({str(item["duration"]) for item in related_careers})
                st.markdown('<div class="duration-heading">⏳ Typical Programme Duration</div>', unsafe_allow_html=True)
                for duration in durations:
                    st.markdown(f'<div class="duration-box">{safe_text(duration)}</div>', unsafe_allow_html=True)

                with st.expander("Explore Related Careers  ↓"):
                    st.markdown("**Career options connected to this educational path**")
                    for item in related_careers:
                        st.markdown(
                            f'<div class="related-career">'
                            f'<div class="related-career-name">{safe_text(item["career_name"])}</div>'
                            f'<div class="related-career-category">Primary field: {safe_text(item["category"])}</div>'
                            f'</div>',
                            unsafe_allow_html=True
                        )
                        st.caption(f'Duration listed for this career: {item["duration"]}')

    st.divider()
    st.subheader("💡 Before Choosing a Course")
    st.markdown("Consider these three factors before deciding on an educational pathway.")
    guidance_col1, guidance_col2, guidance_col3 = st.columns(3)
    with guidance_col1:
        st.markdown("""
        <div class="guidance-card guidance-one"><h4>📋 Eligibility</h4>
        <p>Check admission requirements, subject combinations, entrance examinations and eligibility criteria.</p></div>
        """, unsafe_allow_html=True)
    with guidance_col2:
        st.markdown("""
        <div class="guidance-card guidance-two"><h4>🏫 Institution</h4>
        <p>Compare recognised institutions, their curriculum, facilities, accreditation and admission procedures.</p></div>
        """, unsafe_allow_html=True)
    with guidance_col3:
        st.markdown("""
        <div class="guidance-card guidance-three"><h4>🎯 Career Goals</h4>
        <p>Consider whether the course develops knowledge and skills relevant to your intended career.</p></div>
        """, unsafe_allow_html=True)

# =====================================
# TAB 2 — COLLEGES
# =====================================

with college_tab:
    st.subheader("Find Your College")
    st.caption("Search by college name, course, district, city, state, institution type or an alternative name.")

    search_text = st.text_input(
        "Search colleges",
        placeholder="Enter college name, course, district, city or keyword...",
        key="education_college_search"
    ).strip().casefold()

    all_states = sorted({
        str(college.get("state", "")).strip()
        for college in colleges
        if college.get("state")
    })

    filter_col1, filter_col2, filter_col3 = st.columns(3)
    with filter_col1:
        selected_state = st.selectbox(
            "Select State / UT",
            ["All States / UTs"] + all_states,
            key="education_college_state"
        )

    available_districts = sorted({
        str(college.get("district", "")).strip()
        for college in colleges
        if college.get("district")
        and (selected_state == "All States / UTs" or college.get("state") == selected_state)
    })
    with filter_col2:
        selected_district = st.selectbox(
            "Select District",
            ["All Districts"] + available_districts,
            key="education_college_district"
        )

    available_cities = sorted({
        str(college.get("city", "")).strip()
        for college in colleges
        if college.get("city")
        and (selected_state == "All States / UTs" or college.get("state") == selected_state)
        and (selected_district == "All Districts" or college.get("district") == selected_district)
    })
    with filter_col3:
        selected_city = st.selectbox(
            "Select City",
            ["All Cities"] + available_cities,
            key="education_college_city"
        )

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
        searchable_text = " ".join(get_searchable_text(value) for value in searchable_values).casefold()

        matches_search = not search_text or search_text in searchable_text
        matches_state = selected_state == "All States / UTs" or college.get("state") == selected_state
        matches_district = selected_district == "All Districts" or college.get("district") == selected_district
        matches_city = selected_city == "All Cities" or college.get("city") == selected_city

        if matches_search and matches_state and matches_district and matches_city:
            filtered_colleges.append(college)

    st.write("")
    result_col1, result_col2 = st.columns([2, 1])
    with result_col1:
        st.markdown("### Available Institutions")
    with result_col2:
        st.markdown(
            f"<p style='text-align:right;color:#52627a;font-weight:700;'>"
            f"Showing {len(filtered_colleges)} of {len(colleges)} colleges</p>",
            unsafe_allow_html=True
        )

    st.info(
        "College details are provided as a starting directory. Courses, eligibility, fees and admission deadlines may change. "
        "Always confirm the latest information on the official college website."
    )

    if filtered_colleges:
        for index, college in enumerate(filtered_colleges):
            college_name = safe_text(college.get("college_name"))
            institution_type = safe_text(college.get("institution_type"))
            admission = safe_text(college.get("admission_information"))
            eligibility = safe_text(college.get("eligibility"))
            courses = college.get("courses", [])
            course_text = safe_text(courses) if courses else "Course list not yet verified."
            website = str(college.get("official_website", "")).strip()

            location_parts = []
            for location in [college.get("city"), college.get("district"), college.get("state")]:
                if location:
                    location = str(location).strip()
                    if location and location not in location_parts:
                        location_parts.append(location)
            location_text = safe_text(", ".join(location_parts))

            with st.container(border=True, key=f"college_card_{index}"):
                st.markdown(f'<div class="college-type">{institution_type}</div>', unsafe_allow_html=True)
                st.markdown(f'<div class="college-name">{college_name}</div>', unsafe_allow_html=True)
                st.markdown(f'<div class="college-location">📍 {location_text}</div>', unsafe_allow_html=True)
                st.markdown('<div class="college-section-title">Admission Information</div>', unsafe_allow_html=True)
                st.markdown(f'<div class="college-detail">{admission}</div>', unsafe_allow_html=True)
                st.markdown('<div class="college-section-title">Eligibility</div>', unsafe_allow_html=True)
                st.markdown(f'<div class="college-detail">{eligibility}</div>', unsafe_allow_html=True)
                st.markdown('<div class="college-section-title">Courses Offered</div>', unsafe_allow_html=True)
                st.markdown(f'<div class="college-detail">{course_text}</div>', unsafe_allow_html=True)
                st.markdown(
                    '<div class="college-note">Check the official website for the latest course list, '
                    'eligibility criteria, fees and admission deadlines.</div>',
                    unsafe_allow_html=True
                )
                if website.startswith(("https://", "http://")):
                    st.link_button(
                        "🌐 Visit Official Website",
                        website,
                        key=f"education_college_website_{index}",
                        use_container_width=True
                    )
                else:
                    st.warning("Official website link is not available.")
    else:
        st.warning("No colleges found. Try another college name, state, district or city, or clear your search filters.")

    st.write("")
    st.divider()
    st.markdown("## Before Choosing a College")
    st.caption("A few important things to check before making an admission decision.")
    guide_col1, guide_col2, guide_col3 = st.columns(3)
    with guide_col1:
        with st.container(border=True):
            st.markdown("### 🎓 Course & Curriculum")
            st.write("Check whether the institution offers your preferred degree, specialisation and updated curriculum.")
    with guide_col2:
        with st.container(border=True):
            st.markdown("### 📋 Admission & Eligibility")
            st.write("Review entrance exams, minimum marks, eligibility rules, application dates and admission procedures.")
    with guide_col3:
        with st.container(border=True):
            st.markdown("### 💰 Fees & Facilities")
            st.write("Compare tuition fees, scholarships, accommodation, placements and available student facilities.")

# =====================================
# FOOTER
# =====================================

st.divider()
st.markdown("""
<div class="footer-text">
    🎯 Career Navigator | Explore educational paths and make informed decisions.
</div>
""", unsafe_allow_html=True)