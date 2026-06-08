import os 
import pandas as pd
import  textract
from tqdm import tqdm 

RESUME_FOLDER = r"C:\Users\rosha\OneDrive\Documents\projects\AI-Powered Semantic Resume Matching & ATS Optimization System\data\raw\resumes\Resumes"

resume_text = []

for file in tqdm(os.listdir(RESUME_FOLDER)):
    file_path = os.path.join(RESUME_FOLDER,file)

    try:
        text = textract.process(file_path).decode("utf-8")

        resume_text.append({
            "file_name":file,
            "resume_text":text 
        })

    except Exception as e:
        print(f"Error processing{file}:{e}")


df=pd.DataFrame(resume_text)
print(df.head())

df.to_csv("data/extracted_text/raw_resume_text.csv",index = False)