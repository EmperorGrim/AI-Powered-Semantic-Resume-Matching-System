from models.ats_scoring import calculate_ats_score

resume_text = """
Python developer with machine learning,
SQL, NLP and TensorFlow experience.

Education
Projects
Skills
Experience
"""


job_description = """
Looking for a Python developer with
machine learning, SQL, NLP,
TensorFlow and Docker skills.
"""

semantic_similarity = 82

result = calculate_ats_score(
    resume_text,
    job_description,

)

print("\n ATS RESULT\n")
for key, value in result.items():
    print(f"{key}:{value}")