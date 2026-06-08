from pathlib import Path
from src.scoring.ats_scoring import calculate_ats_score

BASE_DIR = Path(__file__).resolve().parent.parent

resume_text = open(
    BASE_DIR / "sample_resume.txt",
    encoding="utf-8"
).read()

job_description = open(
    BASE_DIR / "sample_job_description.txt",
    encoding="utf-8"
).read()

result = calculate_ats_score(
    resume_text,
    job_description
)

print(result)