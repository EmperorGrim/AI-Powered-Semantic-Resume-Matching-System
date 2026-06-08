import streamlit as st
import sys
import pandas as pd
import os
from utils import extract_text_from_pdf

st.set_page_config(
    page_title = "Ai Resume Matcher",
    layout = "wide"
)

st.title("Semenatic Resume Search")
st.write("Upload resume")

uploaded_resumes = st.file_uploader(
    "upload resume",
    type = ["pdf","txt","docx"],
    accept_multiple_files = True
)

jod_description = st.text_area(
    "paste the Job Describtion",
    height = 250
)

analyze_button = st.button("Analyze resume")

project_root = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..")
)

sys.path.append(project_root)

from models.ats_scoring import calculate_ats_score 

if analyze_button:
    if not uploaded_resumes:
        st.warning("please upload resume")

    elif not jod_description:
        st.warning("please enter job description")

    else:
        result = []

        for resume in uploaded_resumes:

            st.write(f"Analyzing {resume.name}...")

            resume_text = extract_text_from_pdf(resume)

            score_data = calculate_ats_score(
                resume_text,
                jod_description   
            )

            result.append({
                "Resume": resume.name,
                "ATS Score": score_data["final_ats_score"],
                "Semantic Similarity": score_data["semantic_similarity"],
                "Skill Score": score_data["skill_score"],
                "Keyword Score": score_data["keyword_score"],
                "Completeness": score_data["resume_completeness_score"]
            })

        results_df = pd.DataFrame(result)

        results_df = results_df.sort_values(
            by="ATS Score",
            ascending=False
        )

        st.subheader("Resume Rankings")

        st.dataframe(results_df)