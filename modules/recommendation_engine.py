
import json
import re
from pathlib import Path


# =====================================
# PROJECT PATH
# =====================================

BASE_DIR = Path(__file__).parent.parent
CAREER_DATA_FILE = BASE_DIR / "data" / "careers.json"


# =====================================
# LOAD CAREER DATA
# =====================================

def load_careers():

    with open(CAREER_DATA_FILE, "r", encoding="utf-8") as file:
        careers = json.load(file)

    return careers


# =====================================
# CONVERT VALUES INTO LISTS
# =====================================

def convert_to_list(value):

    if isinstance(value, list):

        return [
            item.strip()
            for item in value
            if isinstance(item, str) and item.strip()
        ]

    if isinstance(value, str):

        return [
            item.strip()
            for item in value.split(",")
            if item.strip()
        ]

    return []


# =====================================
# NORMALIZE TEXT
# =====================================

def normalize_text(value):

    return re.sub(
        r"[^a-z0-9]+",
        "",
        str(value).casefold()
    )


# =====================================
# CALCULATE INTEREST MATCH
# =====================================

def calculate_interest_match(student_interests, career_interests):

    student_interests = {
        interest.casefold()
        for interest in convert_to_list(student_interests)
    }

    career_interests = {
        interest.casefold()
        for interest in convert_to_list(career_interests)
    }

    if not career_interests:
        return 0, []

    matched = student_interests.intersection(career_interests)

    score = (len(matched) / len(career_interests)) * 100

    return round(score, 2), sorted(matched)


# =====================================
# CALCULATE SKILL MATCH
# =====================================

def calculate_skill_match(student_skills, required_skills):

    student_skills = {
        skill.casefold()
        for skill in convert_to_list(student_skills)
    }

    required_skills = {
        skill.casefold()
        for skill in convert_to_list(required_skills)
    }

    if not required_skills:
        return 0, [], []

    matched = student_skills.intersection(required_skills)

    missing = required_skills - student_skills

    score = (len(matched) / len(required_skills)) * 100

    return (
        round(score, 2),
        sorted(matched),
        sorted(missing)
    )


# =====================================
# CALCULATE EDUCATION RELEVANCE
# =====================================

def calculate_education_match(profile, career):

    education_level = str(
        profile.get("education_level") or ""
    ).casefold()

    degree = str(
        profile.get("degree_or_stream") or ""
    ).strip()

    normalized_degree = normalize_text(degree)

    education_paths = {
        normalize_text(path)
        for path in convert_to_list(
            career.get("education_paths", [])
        )
    }

    relevant_streams = {
        normalize_text(stream)
        for stream in convert_to_list(
            career.get("relevant_streams", [])
        )
    }

    # Exact education pathway match
    if normalized_degree and normalized_degree in education_paths:
        return 100

    # Higher secondary students
    if "higher secondary" in education_level:

        if normalized_degree in {"", "notdecided", "other"}:
            return 50

        return 100 if normalized_degree in relevant_streams else 0

    # School students exploring future possibilities
    if "school student" in education_level:
        return 70

    # Career explorers
    if "career explorer" in education_level:
        return 70

    # Diploma students without an exact pathway match
    if "diploma student" in education_level:
        return 50

    # Undergraduate, postgraduate and graduate students
    # receive a neutral score when no exact pathway is found.
    if (
        "undergraduate" in education_level
        or "postgraduate" in education_level
        or "graduate" in education_level
    ):
        return 50

    # Unknown or incomplete education information
    return 50


# =====================================
# CALCULATE TOTAL CAREER MATCH
# =====================================

def calculate_match(profile, career):

    student_interests = convert_to_list(
        profile.get("interests", [])
    )

    student_skills = convert_to_list(
        profile.get("skills", [])
    )

    interest_score, matched_interests = calculate_interest_match(
        student_interests,
        career.get("interests", [])
    )

    skill_score, matched_skills, missing_skills = calculate_skill_match(
        student_skills,
        career.get("required_skills", [])
    )

    education_score = calculate_education_match(
        profile,
        career
    )

    # Weighted matching score
    total_score = (
        interest_score * 0.40
        + skill_score * 0.40
        + education_score * 0.20
    )

    # Support multiple career categories
    categories = convert_to_list(
        career.get("categories", [])
    )

    if not categories:

        categories = convert_to_list(
            career.get("category", "Other")
        )

    primary_category = (
        career.get("category")
        or categories[0]
        or "Other"
    )

    return {

        "career_id": career.get("career_id", ""),
        "career_name": career.get("career_name", ""),
        "category": primary_category,
        "categories": categories,
        "description": career.get("description", ""),

        # Matching scores
        "matching_score": round(total_score, 2),
        "interest_score": interest_score,
        "skill_score": skill_score,
        "education_score": education_score,

        # Interest and skill matching
        "matched_interests": matched_interests,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,

        # Education and learning information
        "education_paths": career.get("education_paths", []),
        "learning_direction": career.get("learning_direction", []),
        "education_duration": career.get("education_duration", {}),
        "additional_learning_time": career.get(
            "additional_learning_time", ""
        ),

        # Salary information
        "salary_india": career.get("salary_india", {}),

        # Career demand information
        "demand_level": career.get(
            "demand_level", "Not available"
        ),

        "demand_note": career.get("demand_note", ""),

        # Career details
        "job_responsibilities": career.get(
            "job_responsibilities", []
        ),

        "career_progression": career.get(
            "career_progression", []
        ),

        # Career development
        "certifications": career.get("certifications", []),
        "practical_projects": career.get("practical_projects", []),
        "practical_experience": career.get(
            "practical_experience", []
        ),

        # Example organisations
        "example_employers": career.get(
            "example_employers", []
        )
    }


# =====================================
# GET TOP CAREER RECOMMENDATIONS
# =====================================

def get_recommendations(profile, limit=5):

    if not isinstance(profile, dict):
        return []

    careers = load_careers()

    recommendations = []

    for career in careers:

        result = calculate_match(profile, career)

        # Keep the existing rule:
        # at least one interest must match.
        if not result["matched_interests"]:
            continue

        recommendations.append(result)

    # Highest score first.
    # Additional score fields provide consistent tie-breaking.
    recommendations.sort(
        key=lambda item: (
            -item["matching_score"],
            -item["interest_score"],
            -item["skill_score"],
            -item["education_score"],
            item["career_name"].casefold()
        )
    )

    return recommendations[:max(0, int(limit))]
