from src.features import jd_resume_features

def rank_job(parsed_resumes: list, job_text: str, must_have_list: list, min_exp_years: float = 2.0) -> list:
    """Combines features into a single ranking score and generates status."""
    rows = []
    must_total = len(must_have_list)
    
    for res_data in parsed_resumes:
        filename = res_data["filename"]
        parsed = res_data["parsed"]
        f = jd_resume_features(job_text, must_have_list, parsed)
        
        score = (
            0.55 * f["sim_embedding"] + 
            0.35 * (f["rule_musthave_hits"] / max(1, must_total)) + 
            0.10 * min(1.0, f["years_exp"] / min_exp_years) - 
            f["gap_penalty"]
        )
        score = max(0.0, min(score, 1.0))
        
        status = "Shortlisted" if f["rule_musthave_hits"] >= 2 and f["years_exp"] >= min_exp_years else "Rejected"
        
        rows.append({
            "Candidate": filename,
            "Score": round(score, 4),
            "Matched Skills": f"{f['rule_musthave_hits']}/{must_total}",
            "Experience (Years)": f["years_exp"],
            "Status": status
        })
        
    # Sort candidates in descending order of score
    rows.sort(key=lambda x: x["Score"], reverse=True)
    return rows