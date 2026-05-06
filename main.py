import os
import csv
from pathlib import Path
from src.ingest import read_text
from src.extract import parse_resume
from src.rank import rank_job

def main():
    print("=== Modular Automated Resume Screening Application ===\n")
    os.makedirs("resumes", exist_ok=True)
    os.makedirs("data", exist_ok=True)
    os.makedirs("outputs", exist_ok=True)
    
    jd_path = Path("data/job_description.txt")
    if not jd_path.exists():
        jd_path.write_text(
            "We are looking for a Data Analyst with experience in SQL, Excel, and Power BI. "
            "Must have at least 2 years of experience and a degree in technology."
        )
    
    job_text = jd_path.read_text()
    must_have = ["sql", "excel", "power bi"]
    min_exp = 2.0
    
    resumes_dir = Path("resumes")
    if not list(resumes_dir.glob("*")):
        (resumes_dir / "candidate_1.txt").write_text(
            "Experienced Data Analyst with 4 years of experience using Python, SQL, and Excel. "
            "Graduated with B.Tech degree."
        )
        (resumes_dir / "candidate_2.txt").write_text(
            "Junior developer proficient in Java, Spring, and some Python. Experience: 1 year."
        )
        
    print(f"Reading resumes from: {resumes_dir.absolute()}\n")
    
    parsed_resumes = []
    for file_path in resumes_dir.glob("*"):
        if file_path.is_file():
            raw_text = read_text(str(file_path))
            parsed = parse_resume(raw_text)
            parsed_resumes.append({"filename": file_path.name, "parsed": parsed})
            
    # Rank candidates using the modular rank module
    results = rank_job(parsed_resumes, job_text, must_have, min_exp_years=min_exp)
    
    output_path = "outputs/rankings_report.csv"
    keys = results[0].keys() if results else []
    
    with open(output_path, "w", newline="", encoding="utf-8") as output_file:
        dict_writer = csv.DictWriter(output_file, fieldnames=keys)
        dict_writer.writeheader()
        dict_writer.writerows(results)
        
    print(f"Processing complete! Results generated at {output_path}")
    print(f"{'Candidate':<20} | {'Score':<8} | {'Matched Skills':<15} | {'Experience':<10} | {'Status':<12}")
    print("-" * 74)
    for res in results:
        print(f"{res['Candidate']:<20} | {res['Score']:<8.3f} | {res['Matched Skills']:<15} | {res['Experience (Years)']:<10} | {res['Status']:<12}")

if __name__ == "__main__":
    main()