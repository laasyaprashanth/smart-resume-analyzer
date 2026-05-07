"""
Core resume analysis module.

Performs:
- Personal info extraction (email, phone, links)
- Skill extraction via keyword matching
- Field/domain prediction
- Section detection (education, experience, projects, etc.)
- Resume score calculation
- TF-IDF + cosine similarity match against a job description
"""

import re
from typing import Dict, List, Tuple

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from skills_database import SKILLS_DB, ALL_SKILLS


# ---------------- ENTITY EXTRACTION ----------------

EMAIL_RE = re.compile(r'[\w.+-]+@[\w-]+\.[\w.-]+')
PHONE_RE = re.compile(r'(\+?\d{1,3}[\s-]?)?\(?\d{3,4}\)?[\s.-]?\d{3,4}[\s.-]?\d{3,4}')
LINKEDIN_RE = re.compile(r'(linkedin\.com/in/[\w-]+)', re.IGNORECASE)
GITHUB_RE = re.compile(r'(github\.com/[\w-]+)', re.IGNORECASE)


def extract_email(text: str) -> str:
    match = EMAIL_RE.search(text)
    return match.group(0) if match else ""


def extract_phone(text: str) -> str:
    match = PHONE_RE.search(text)
    if match:
        # Remove any whitespace surrounding it
        return match.group(0).strip()
    return ""


def extract_linkedin(text: str) -> str:
    match = LINKEDIN_RE.search(text)
    return match.group(0) if match else ""


def extract_github(text: str) -> str:
    match = GITHUB_RE.search(text)
    return match.group(0) if match else ""


def extract_name(text: str) -> str:
    """Naive name extraction — assumes the first non-empty line near the top is the name."""
    for line in text.strip().splitlines()[:5]:
        line = line.strip()
        if not line:
            continue
        # Skip lines that are clearly contact info
        if "@" in line or any(ch.isdigit() for ch in line):
            continue
        # Skip lines that are clearly section titles
        if line.lower() in {"resume", "curriculum vitae", "cv"}:
            continue
        words = line.split()
        if 1 < len(words) <= 4 and all(w[0].isupper() for w in words if w):
            return line
    return ""


# ---------------- SKILL EXTRACTION ----------------

def extract_skills(text: str, skill_list: List[str] = None) -> List[str]:
    """Find all skills in `skill_list` that appear in text using word-boundary matching."""
    if skill_list is None:
        skill_list = ALL_SKILLS
    text_lower = text.lower()
    found = []
    for skill in skill_list:
        # Word-boundary search to avoid false positives ("r" in "river")
        pattern = r'(?<![a-zA-Z])' + re.escape(skill.lower()) + r'(?![a-zA-Z])'
        if re.search(pattern, text_lower):
            found.append(skill)
    # De-duplicate while preserving original casing from the database
    seen = set()
    return [s for s in found if not (s.lower() in seen or seen.add(s.lower()))]


def predict_field(text: str) -> Tuple[str, Dict[str, int]]:
    """Predict the most likely domain by counting skill matches per category."""
    counts = {}
    for field, skills in SKILLS_DB.items():
        matched = extract_skills(text, skills)
        counts[field] = len(matched)
    if not counts or max(counts.values()) == 0:
        return "Unknown", counts
    best = max(counts, key=counts.get)
    return best, counts


def missing_skills(field: str, found: List[str]) -> List[str]:
    """Return skills from the predicted field that the resume is lacking."""
    if field not in SKILLS_DB:
        return []
    found_lower = {s.lower() for s in found}
    return [s for s in SKILLS_DB[field] if s.lower() not in found_lower]


# ---------------- SECTION DETECTION ----------------

SECTION_KEYWORDS = {
    'objective': ['objective', 'summary', 'profile', 'about me', 'career objective'],
    'education': ['education', 'academic', 'qualification', 'degree'],
    'experience': ['experience', 'employment', 'work history', 'professional experience'],
    'skills': ['skills', 'technical skills', 'core competencies', 'technologies'],
    'projects': ['projects', 'personal projects', 'academic projects'],
    'certifications': ['certifications', 'certificates', 'courses', 'training'],
    'achievements': ['achievements', 'awards', 'honors', 'accomplishments'],
    'hobbies': ['hobbies', 'interests'],
}


def detect_sections(text: str) -> Dict[str, bool]:
    """Returns which standard resume sections are present."""
    text_lower = text.lower()
    result = {}
    for section, keywords in SECTION_KEYWORDS.items():
        result[section] = any(kw in text_lower for kw in keywords)
    return result


# ---------------- SCORE ----------------

def calculate_score(text: str, sections: Dict[str, bool]) -> Tuple[int, List[str]]:
    """
    Return a score 0-100 + list of suggestions for what's missing.
    Weighting reflects what recruiters / ATS systems care about most.
    """
    score = 0
    suggestions = []

    # Contact information (25 pts total)
    if extract_email(text):
        score += 10
    else:
        suggestions.append("Add a professional email address.")
    if extract_phone(text):
        score += 10
    else:
        suggestions.append("Add your phone number for recruiters to reach you.")
    if extract_linkedin(text):
        score += 5
    else:
        suggestions.append("Add a LinkedIn profile link — recruiters expect it.")

    # Sections (60 pts total)
    section_weights = {
        'objective': 8,
        'education': 12,
        'experience': 15,
        'skills': 10,
        'projects': 10,
        'certifications': 5,
    }
    for section, weight in section_weights.items():
        if sections.get(section):
            score += weight
        else:
            suggestions.append(f"Add a '{section.title()}' section to strengthen your resume.")

    # Length sanity check (10 pts)
    word_count = len(text.split())
    if 250 <= word_count <= 1200:
        score += 10
    elif word_count < 250:
        suggestions.append(f"Resume is too short ({word_count} words). Aim for 350–800 words.")
    else:
        suggestions.append(f"Resume is quite long ({word_count} words). Try to keep it under 1 page (~600 words) for early-career roles.")

    # GitHub bonus (5 pts) — particularly relevant for tech roles
    if extract_github(text):
        score += 5
    else:
        suggestions.append("Add your GitHub link to showcase code samples.")

    return min(score, 100), suggestions


# ---------------- TF-IDF SIMILARITY VS JOB DESCRIPTION ----------------

def jd_match_score(resume_text: str, jd_text: str) -> float:
    """
    Compute cosine similarity (TF-IDF) between resume and job description.
    Returns a percentage 0-100.
    """
    if not resume_text.strip() or not jd_text.strip():
        return 0.0
    vectorizer = TfidfVectorizer(stop_words='english', ngram_range=(1, 2))
    try:
        tfidf = vectorizer.fit_transform([resume_text, jd_text])
        sim = cosine_similarity(tfidf[0:1], tfidf[1:2])[0][0]
    except ValueError:
        return 0.0
    return round(float(sim) * 100, 2)


def jd_missing_keywords(resume_text: str, jd_text: str, top_n: int = 15) -> List[str]:
    """
    Return important keywords from the JD that the resume is missing.
    Uses TF-IDF on the JD to surface what matters most.
    """
    if not jd_text.strip():
        return []
    vectorizer = TfidfVectorizer(stop_words='english', max_features=50, ngram_range=(1, 2))
    try:
        tfidf = vectorizer.fit_transform([jd_text])
    except ValueError:
        return []
    feature_names = vectorizer.get_feature_names_out()
    scores = tfidf.toarray()[0]
    # Sort by importance
    ranked = sorted(zip(feature_names, scores), key=lambda x: x[1], reverse=True)
    resume_lower = resume_text.lower()
    missing = [kw for kw, _ in ranked if kw.lower() not in resume_lower]
    return missing[:top_n]


# ---------------- ALL-IN-ONE ENTRY POINT ----------------

def analyze_resume(text: str, jd_text: str = "") -> Dict:
    """Run the full pipeline and return a structured report."""
    sections = detect_sections(text)
    score, suggestions = calculate_score(text, sections)
    field, field_counts = predict_field(text)
    found_skills = extract_skills(text)
    missing = missing_skills(field, found_skills) if field != "Unknown" else []

    report = {
        "name": extract_name(text),
        "email": extract_email(text),
        "phone": extract_phone(text),
        "linkedin": extract_linkedin(text),
        "github": extract_github(text),
        "word_count": len(text.split()),
        "predicted_field": field,
        "field_counts": field_counts,
        "skills_found": found_skills,
        "skills_missing": missing[:20],  # cap for readability
        "sections": sections,
        "score": score,
        "suggestions": suggestions,
    }

    if jd_text.strip():
        report["jd_match"] = jd_match_score(text, jd_text)
        report["jd_missing_keywords"] = jd_missing_keywords(text, jd_text)

    return report
