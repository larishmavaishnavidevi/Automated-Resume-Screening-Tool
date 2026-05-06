import os
import json
import csv
import datetime
from pathlib import Path
import re
import numpy as np
from docx import Document
from pdfminer.high_level import extract_text
from rapidfuzz import process, fuzz

# --- Ingestion Utilities ---
def read_text_from_file(file_path: str) -> str:
    path = Path(file_path)
    txt = ""
    if path.suffix.lower() == ".pdf":
        txt = extract_text(file_path)
    elif path.suffix.lower() == ".docx":
        doc = Document(file_path)
        txt = "\n".join([p.text for p in doc.paragraphs])
    elif path.exists():
        txt = path.read_text(encoding="utf-8")
    return re.sub(r'\s+', ' ', txt).strip()

# --- Skill and Entity Extraction ---
SKILLS = [
    "python", "pandas", "numpy", "scikit-learn", "tensorflow", "pytorch",
    "sql", "power bi", "excel", "aws", "azure", "gcp", "react", "node",
    "django", "flask", "java", "spring", "salesforce", "nosql", "mongodb",
    "docker", "kubernetes", "c++", "c", "git", "linux"
]
NORM = {s: s for s in SKILLS}

def fuzzy_skills(text: str, cutoff=80) -> list:
    tokens = set(re.findall(r"[a-zA-Z\+\#\.]{2,}", text.lower()))
    hits = set()
    for t in tokens:
        m = process.extractOne(t, SKILLS, scorer=fuzz.token_sort_ratio)
        if m and m[1] >= cutoff:
            hits.add(NORM[m[0]])
    return sorted(list(hits))

def total_years(text: str) -> float:
    yrs = 0.0
    for m in re.finditer(r'(\d+(?:\.\d+)?)\s*(?:\+?\s*)?(years|yrs|y)\b', text.lower()):
        try:
            yrs = max(yrs, float(m.group(1)))
        except ValueError:
            continue
    return float(yrs)

def parse_resume(raw_text: str) -> dict:
    skills = fuzzy_skills(raw_text)
    years_exp = total_years(raw_text)
    education = None
    text_lower = raw_text.lower()
    if "b.tech" in text_lower or "btech" in text_lower or "bachelor" in text_lower:
        education = "B.Tech"
    return {
        "skills": skills,
        "years_exp": years_exp,
        "education": education
    }

# --- Scoring Utility ---
def calculate_score(skills, years_exp, education, job_desc_text, must_have_list, min_exp_years):
    skills_set = set(skills)
    hits = sum(1 for s in must_have_list if s.lower() in skills_set)
    gap_penalty = 0.1 * (len(must_have_list) - hits)

    jd_words = set(job_desc_text.lower().split())
    overlap = len(jd_words.intersection(skills_set))
    sim_score = min(1.0, overlap / max(1, len(jd_words)))

    score = (
        0.55 * sim_score + 
        0.35 * (hits / max(1, len(must_have_list))) + 
        0.10 * min(1.0, years_exp / max(0.1, min_exp_years)) - 
        gap_penalty
    )
    return {
        "score": max(0.0, min(score, 1.0)),
        "hits": hits,
        "total": len(must_have_list),
        "years_exp": years_exp
    }

# --- Main Execution Pipeline ---
def main():
    print("=== Starting Automated Resume Screening Application ===\n")
    os.makedirs("resumes", exist_ok=True)
    os.makedirs("data", exist_ok=True)
    os.makedirs("outputs", exist_ok=True)

    jd_path = Path("data/job_description.txt")
    if not jd_path.exists():
        jd_path.write_text(
            "We are looking for a Data Analyst with experience in SQL, Excel, and Power BI. "
            "Must have at least 2 years of experience and a degree in technology."
        )

    job_desc_text = jd_path.read_text()
    must_have = ["sql", "excel", "power bi"]
    min_exp_years = 2.0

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
    results = []

    for file_path in resumes_dir.glob("*"):
        if file_path.is_file():
            raw_text = read_text_from_file(str(file_path))
            parsed = parse_resume(raw_text)
            res_score = calculate_score(
                parsed["skills"], parsed["years_exp"], parsed["education"],
                job_desc_text, must_have, min_exp_years
            )
            status = "Shortlisted" if res_score["hits"] >= 2 and res_score["years_exp"] >= min_exp_years else "Rejected"

            results.append({
                "Candidate": file_path.name,
                "Score": round(res_score["score"], 4),
                "Matched Skills": f"{res_score['hits']}/{res_score['total']}",
                "Experience (Years)": res_score["years_exp"],
                "Status": status
            })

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