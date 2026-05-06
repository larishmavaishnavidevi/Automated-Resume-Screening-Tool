import streamlit as st
import pandas as pd
from pathlib import Path
from src.ingest import read_text
from src.extract import parse_resume
from src.rank import rank_job

st.set_page_config(page_title="Automated Resume Screening Tool", layout="wide")

st.title("📄 Automated Resume Screening Tool")
st.markdown("Upload resumes and compare them against your job description.")

# Sidebar Controls
st.sidebar.header("Job Description Settings")
job_desc_input = st.sidebar.text_area(
    "Job Description", 
    "We are looking for a Data Analyst with experience in SQL, Excel, and Power BI. Must have at least 2 years of experience."
)
must_have_input = st.sidebar.text_input("Must-have skills (comma-separated)", "sql, excel, power bi")
min_exp = st.sidebar.slider("Minimum Experience (Years)", 0.0, 10.0, 2.0)

# Main Dashboard
uploaded_files = st.file_uploader("Upload Resumes (.txt, .pdf, .docx)", accept_multiple_files=True)

if st.button("Run Screening") and uploaded_files:
    must_have_list = [s.strip() for s in must_have_input.split(",")]
    parsed_resumes = []
    
    # Process Files
    for file in uploaded_files:
        temp_path = Path("resumes") / file.name
        with open(temp_path, "wb") as f:
            f.write(file.getbuffer())
            
        raw_text = read_text(str(temp_path))
        parsed = parse_resume(raw_text)
        parsed_resumes.append({"filename": file.name, "parsed": parsed})
        
    # Rank Job
    results = rank_job(parsed_resumes, job_desc_input, must_have_list, min_exp_years=min_exp)
    
    # Display Results
    st.success("Screening Complete!")
    df_results = pd.DataFrame(results)
    st.dataframe(df_results, use_container_width=True)
    
    # Download Results Button
    csv = df_results.to_csv(index=False).encode('utf-8')
    st.download_button(
        label="Download Results as CSV",
        data=csv,
        file_name='screening_report.csv',
        mime='text/csv',
    )