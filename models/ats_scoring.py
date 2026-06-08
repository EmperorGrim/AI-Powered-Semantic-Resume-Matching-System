from src.preprocessing.skill_extraction import extract_skills
from sklearn.feature_extraction.text import CountVectorizer
from models.resume_matching import semantic_similarity_score
from src.feedback.feedback_generator import generate_resume_feedback


def skill_match_score(resume_text,jd_text):
    resume_skills = extract_skills(resume_text)
    jd_skills = extract_skills(jd_text)


    matched_skills = list(set(resume_skills)&set(jd_skills))
    missing_skills = list(set(jd_skills)-set(resume_skills))


    if len(jd_skills) == 0:
        score = 0
    
    else:
        score = (len(matched_skills)/len(jd_skills))*100

    return{
        "skill_score": float(round(score, 2)),
        "matched_skills": matched_skills,
        "missing_skills": missing_skills
    }

def resume_completness_score(resume_text):

    sections = [
        "education",
        "experience",
        "skills",
        "projects",
        "certifications"        
    ]

    found_sections = 0

    resume_text = resume_text.lower()

    for section in sections:

        if section in resume_text:
            found_sections +=1

    score = (found_sections/len(sections))*100

    return float(round(score,2))


def keyword_match_score(resume_text,jd_text):
    vector = CountVectorizer(stop_words="english")

    vectors =  vector.fit_transform([
        resume_text,
        jd_text 
    ])

    feature_name = vector.get_feature_names_out()
    resume_vector = vectors.toarray()[0]
    jd_vector = vectors.toarray()[1]

    matched_keywords = 0
    total_keywords = 0

    for i in range(len(feature_name)):
        if jd_vector[i] > 0:
            total_keywords += 1

            if resume_vector[i] > 0:
                matched_keywords +=1
    
    if total_keywords == 0:
        return 0
    
    score = (matched_keywords/total_keywords)*100

    return float(round(score,2))


def calculate_ats_score(
        resume_text,
        jd_text,
):

    semantic_similarity = semantic_similarity_score(
            resume_text,
            jd_text
        )

    skill_result = skill_match_score(resume_text,jd_text)

    completness_score = resume_completness_score(
        resume_text
    )

    keyword_score = keyword_match_score(
        resume_text,
        jd_text
    )

    final_score = (
        0.35 * skill_result["skill_score"] +
        0.35 * semantic_similarity +
        0.15 * keyword_score +
        0.15 * completness_score
    )

    result = {
        "final_ats_score": float(round(final_score, 2)),

        "semantic_similarity": round(
            semantic_similarity,
            2
        ),

        "skill_score": skill_result["skill_score"],

        "keyword_score": keyword_score,

        "resume_completeness_score":
        completness_score,

        "matched_skills":
        skill_result["matched_skills"],

        "missing_skills":
        skill_result["missing_skills"]
    }

    feedback = generate_resume_feedback(result)

    result["feedback"] = feedback

    return result
