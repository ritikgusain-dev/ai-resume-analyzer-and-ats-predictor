import json
import re
from pathlib import Path

SKILL_FILE = Path(__file__).resolve().parent.parent / "data" / "skills.json"


def load_skills():
    with open(SKILL_FILE, encoding="utf-8") as file:
        return json.load(file)


def extract_skills(text, skill_list):
    # Find skills from the skill list in text
    matches = []
    text_lower = text.lower()
    for skill in skill_list:
        pattern = r"\b" + re.escape(skill.lower()) + r"\b"
        if re.search(pattern, text_lower):
            matches.append(skill)
    return sorted(set(matches))


def calculate_skill_match(resume_skills, jd_skills):
    # Percent of JD skills covered in resume
    if not jd_skills:
        return 0.0
    matched = len([skill for skill in jd_skills if skill in resume_skills])
    return matched / len(jd_skills)
