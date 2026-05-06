import re
from rapidfuzz import process, fuzz

# Curated skills dictionary
SKILLS = [
    "python", "pandas", "numpy", "scikit-learn", "tensorflow", "pytorch",
    "sql", "power bi", "excel", "aws", "azure", "gcp", "react", "node",
    "django", "flask", "java", "spring", "salesforce", "nosql", "mongodb",
    "docker", "kubernetes", "c++", "c", "git", "linux"
]
NORM = {s: s for s in SKILLS}

def fuzzy_skills(text: str, cutoff=80) -> list:
    """Applies fuzzy string matching to extract predefined technical skills."""
    tokens = set(re.findall(r"[a-zA-Z\+\#\.]{2,}", text.lower()))
    hits = set()
    for t in tokens:
        m = process.extractOne(t, SKILLS, scorer=fuzz.token_sort_ratio)
        if m and m[1] >= cutoff:
            hits.add(NORM[m[0]])
    return sorted(list(hits))

def total_years(text: str) -> float:
    """Estimates the candidate's years of experience."""
    yrs = 0.0
    for m in re.finditer(r'(\d+(?:\.\d+)?)\s*(?:\+?\s*)?(years|yrs|y)\b', text.lower()):
        try:
            yrs = max(yrs, float(m.group(1)))
        except ValueError:
            continue
    return float(yrs)

def parse_resume(raw_text: str) -> dict:
    """Returns parsed skills, experience, and education."""
    return {
        "skills": fuzzy_skills(raw_text),
        "years_exp": total_years(raw_text),
        "education": "B.Tech" if "b.tech" in raw_text.lower() or "btech" in raw_text.lower() else None
    }