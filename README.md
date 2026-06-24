# AI Resume + ATS Optimizer

This is a student-level Machine Learning and NLP project built with Flask, simple HTML/CSS, and Python.

## Project Goal
Compare a candidate resume with a job description and produce:
- ATS Score
- Match Score
- Missing Skills
- Matching Skills
- Resume Feedback
- Improvement Suggestions

## Project Structure
- `app.py`: main Flask application
- `templates/index.html`: simple webpage form and results
- `static/css/style.css`: minimal styling
- `utils/`: helper functions for PDF parsing, text cleaning, skills, and scoring
- `models/analysis.py`: result data class
- `data/skills.json`: a list of skills used for extraction

## ML/NLP Concepts
- PDF Resume Parsing
- Text Cleaning
- Tokenization
- Skill Extraction
- Keyword Matching
- TF-IDF Vectorization
- Sentence-BERT Embeddings
- Cosine Similarity
- ATS Score Calculation
- Resume Improvement Suggestions

## Run Locally
1. Create a virtual environment:
   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```
2. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```
3. Start the app:
   ```powershell
   python app.py
   ```
4. Open `http://127.0.0.1:5000`

## Notes
- UI is intentionally simple and beginner-friendly.
- Code is broken into small functions for clarity.
- No React, Bootstrap, or advanced frontend frameworks.
- Flask routes are minimal and easy to understand.

## File Explanations
- `app.py`: handles route, form submission, and assembling analysis data.
- `utils/pdf_parser.py`: extracts plain text from PDF file.
- `utils/text_utils.py`: cleans text and tokenizes words.
- `utils/skill_utils.py`: loads a skill list and finds matching skills.
- `utils/scoring.py`: calculates keywords, similarity, ATS score, and feedback.
- `models/analysis.py`: stores result values returned to the template.
