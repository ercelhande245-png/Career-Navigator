
from modules.recommendation_engine import get_recommendations


# =====================================
# SAMPLE STUDENT PROFILE
# =====================================

student_profile = {

     "education_level": "Higher Secondary Student",

    "degree_or_stream": "Commerce",

    "interests": [
         "Business",
    "Banking/Finance",
    "Sales/Marketing",
    "Media/Communication"
    ],

    "skills": [
        "Communication",
        "Excel",
        "Mathematics",
        "Writing",
        "Teamwork"
    ]

}


# =====================================
# GET RECOMMENDATIONS
# =====================================

recommendations = get_recommendations(
    student_profile,
    limit=5
)


# =====================================
# DISPLAY RESULTS
# =====================================

print("\n========== AI CAREER NAVIGATOR ==========")

print("\nTOP 5 CAREER RECOMMENDATIONS\n")


for index, career in enumerate(recommendations, start=1):

    print(f"\n{index}. {career['career_name']}")

    print(f"Category: {career['category']}")

    print(f"Matching Score: {career['matching_score']}%")

    print(f"Interest Score: {career['interest_score']}%")

    print(f"Skill Score: {career['skill_score']}%")

    print(f"Education Relevance: {career['education_score']}%")

    print(f"Matched Skills: {career['matched_skills']}")

    print(f"Skills to Develop: {career['missing_skills']}")

    print("-" * 50)
