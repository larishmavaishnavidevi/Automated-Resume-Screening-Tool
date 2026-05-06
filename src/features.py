import json

def jd_resume_features(job_text: str, must_have_list: list, parsed_resume: dict) -> dict:
    """Computes similarity metrics, must-have coverage, and gap penalties."""
    skills = set(parsed_resume.get("skills", []))
    hits = sum(1 for s in must_have_list if s.lower() in skills)
    years = parsed_resume.get("years_exp") or 0.0
    gap_penalty = 0.1 * (len(must_have_list) - hits)
    
    jd_words = set(job_text.lower().split())
    overlap = len(jd_words.intersection(skills))
    sim = min(1.0, overlap / max(1, len(jd_words)))
    
    return {
        "sim_embedding": sim,
        "rule_musthave_hits": hits,
        "rule_musthave_total": len(must_have_list),
        "years_exp": years,
        "gap_penalty": gap_penalty
    }