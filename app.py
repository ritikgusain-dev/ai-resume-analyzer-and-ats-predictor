from flask import Flask, render_template, request
from utils.pdf_parser import extract_text_from_pdf
from utils.text_utils import clean_text, tokenize_text, detect_sections
from utils.skill_utils import load_skills, extract_skills, calculate_skill_match
from utils.scoring import (
    extract_keywords,
    calculate_semantic_similarity,
    calculate_ats_score,
    build_feedback,
)
from models.analysis import AnalysisResult

app = Flask(__name__)

skills_list = load_skills()

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    error = None
    if request.method == "POST":
        resume_file = request.files.get("resume_file")
        job_description = request.form.get("job_description", "")

        if not resume_file or not job_description:
            error = "Please upload a resume and paste the job description."
        else:
            resume_text = extract_text_from_pdf(resume_file)
            clean_resume = clean_text(resume_text)
            clean_jd = clean_text(job_description)

            resume_tokens = tokenize_text(clean_resume)
            jd_tokens = tokenize_text(clean_jd)

            resume_skills = extract_skills(clean_resume, skills_list)
            jd_skills = extract_skills(clean_jd, skills_list)
            skill_match = calculate_skill_match(resume_skills, jd_skills)

            keywords = extract_keywords(clean_resume, clean_jd)
            semantic_similarity = calculate_semantic_similarity(clean_resume, clean_jd)

            sections = detect_sections(clean_resume)
            ats_score = calculate_ats_score(skill_match, keywords, sections, semantic_similarity)
            feedback = build_feedback(skill_match, keywords, sections, semantic_similarity)

            result = AnalysisResult(
                ats_score=ats_score,
                match_score=int(round((skill_match + len(keywords) / 10 + semantic_similarity) * 33.3)),
                missing_skills=[skill for skill in jd_skills if skill not in resume_skills],
                matching_skills=[skill for skill in resume_skills if skill in jd_skills],
                resume_feedback=feedback["resume_feedback"],
                improvement_suggestions=feedback["suggestions"],
                keywords=keywords,
                section_presence=sections,
                semantic_similarity=round(semantic_similarity, 2),
            )

    return render_template("index.html", result=result, error=error)

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False, use_reloader=False)
