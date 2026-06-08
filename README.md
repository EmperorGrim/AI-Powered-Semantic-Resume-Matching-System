# AI-Powered Semantic Resume Matching & ATS Optimization System

An NLP-based resume screening system that evaluates resumes against job descriptions using semantic similarity, skill matching, keyword analysis, and resume completeness scoring. The project focuses on building an explainable and extensible ATS-inspired framework that provides score breakdowns and actionable feedback for improving resumes.

---

# Features

- Semantic resume-job description matching using TF-IDF and cosine similarity.
- Skill extraction and skill match scoring.
- Keyword-based relevance analysis.
- Resume completeness evaluation.
- Explainable ATS score breakdown.
- Personalized resume feedback generation.
- Candidate ranking based on overall ATS score.
- Modular architecture for easy experimentation and future enhancements.
- Streamlit-based interface for interactive usage.

---

# System Architecture

```
                Job Description
                       │
                       ▼
               Text Preprocessing
                       │
                       ▼
                 Feature Extraction
                       │
        ┌──────────────┼──────────────┐
        ▼              ▼              ▼
 Semantic Similarity  Skill Match   Keyword Match
        │              │              │
        └──────────────┼──────────────┘
                       ▼
            Resume Completeness Score
                       │
                       ▼
                ATS Score Calculation
                       │
                       ▼
                Resume Ranking
                       │
                       ▼
              Feedback Generation
```

---

# Tech Stack

### Programming Language

- Python

### Libraries and Frameworks

- Pandas
- NumPy
- Scikit-learn
- NLTK
- Streamlit

### Machine Learning Techniques

- TF-IDF Vectorization
- Cosine Similarity
- Feature Engineering
- Keyword Matching
- Score Aggregation

### Development Tools

- VS Code
- Git
- GitHub

---

# Project Structure

```
.
├── app/
├── data/
├── JD/
├── models/
├── notebooks/
├── src/
├── test/
├── sample_job_description.txt
├── sample_resume.txt
├── README.md
└── .gitignore
```


# Current Components

- Resume preprocessing
- Feature engineering
- Semantic similarity scoring
- Skill matching
- Keyword scoring
- Resume completeness scoring
- ATS score calculation
- Candidate ranking
- Feedback generation

---

I will be refining and experimenting with the project with new techinques.

---
