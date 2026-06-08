def generate_resume_feedback(result):

    feedback = []

    final_score = result["final_ats_score"]

    if final_score >=85:
        feedback.append("Excellent resume match,Your resume strongly matches the job description ")

    elif final_score>=70:
        feedback.append("good resume but still need improvenment")
    
    elif final_score >= 50:
        feedback.append("moderate resume.Important improvenments are recommended")

    else:
        feedback.append("low ats resulr,Sigificant improvenment needed")

        semantic_score = result['"semantic_similarity']

    semantic_score = result["semantic_similarity"]


    if semantic_score >= 80:
        feedback.append(
            "Resume content aligns very well with the job description."
        )

    elif semantic_score >= 60:
        feedback.append(
            "Resume is reasonably aligned with the job description."
        )

    else:
        feedback.append(
            "Improve resume wording to better match the job description."
        )

    missing_skills = result["missing_skills"]

    if len(missing_skills) == 0:
        feedback.append(
            "All important technical skills were detected in your resume."
        )

    else:
        feedback.append(
            f"Add missing skills: {', '.join(missing_skills[:10])}"
        )
    
    completeness_score = result["resume_completeness_score"]

    if completeness_score >= 80:
        feedback.append(
            "Resume structure and sections are well organized."
        )

    elif completeness_score >= 60:
        feedback.append(
            "Consider improving resume formatting and section completeness."
        )

    else:
        feedback.append(
            "Important resume sections may be missing. Add projects, skills, certifications, or experience sections."
        )


    keyword_score = result["keyword_score"]

    if keyword_score < 50:
        feedback.append(
            "Increase important ATS keywords from the job description."
        )

    feedback.append(
        "Use measurable achievements in project descriptions (example: improved accuracy by 15%)."
   
    )

    feedback.append(
        "Use action verbs like developed, implemented, optimized, engineered, designed."
    )

    return feedback