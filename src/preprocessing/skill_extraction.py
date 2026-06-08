SKILLS = [
    "python",
    "machine learning",
    "deep learning",
    "tensorflow",
    "pytorch",
    "sql",
    "nlp",
    "data analysis",
    "power bi",
    "tableau",
    "aws",
    "docker",
    "kubernetes",
    "java",
    "c++",
    "flask",
    "django",
    "scikit-learn"
]

def extract_skills(text):
    text = text.lower()
    extracted = []

    for skills in SKILLS:
        if skills in text:
            extracted.append(skills)

    return (list(set(extracted)))


