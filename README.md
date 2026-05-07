# Smart Resume Analyzer

An AI-powered resume analysis tool that scores resumes, extracts skills, predicts career fields, and offers personalized recommendations — built with **Python, NLP, TF-IDF, and Streamlit**.

This project is suitable as a final-year ML project: it demonstrates real NLP techniques (tokenization, keyword extraction, TF-IDF vectorization, cosine similarity), file parsing, and a polished web UI.

## Features

- **Resume parsing** — Supports PDF and DOCX files
- **Personal info extraction** — Name, email, phone, LinkedIn, GitHub (regex-based)
- **Skill extraction** — Keyword-based against a curated database of 200+ skills across 7 domains
- **Field prediction** — Predicts career domain (Data Science, Web Dev, Android, iOS, UI/UX, DevOps, Cybersecurity)
- **Resume score (0–100)** — Based on contact info, sections present, length, and links
- **Job description matching** — TF-IDF + cosine similarity to compute a match percentage
- **Missing keyword detection** — Surfaces important JD terms missing from the resume
- **Course recommendations** — Personalized course links for the detected field
- **Resume & interview tip videos** — Curated YouTube resources

## Tech Stack

| Component | Library |
|-----------|---------|
| Web UI | Streamlit |
| PDF parsing | pdfplumber |
| DOCX parsing | python-docx |
| NLP / TF-IDF | scikit-learn |
| Visualizations | Plotly |
| Data display | pandas |

## Project Structure

```
resume_analyzer/
├── app.py                 # Streamlit web app (main entry point)
├── analyzer.py            # Core analysis: scoring, TF-IDF, entity extraction
├── resume_parser.py       # PDF/DOCX text extraction
├── skills_database.py     # Skills, course recommendations, video resources
├── requirements.txt       # Python dependencies
└── README.md
```

## Setup

### 1. Clone or download the project

### 2. Create a virtual environment (recommended)

```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the app

```bash
streamlit run app.py
```

Open the URL shown in the terminal (usually `http://localhost:8501`).

## How It Works

### 1. Text Extraction
PDF files are parsed page-by-page using `pdfplumber`. DOCX files are parsed using `python-docx`, including text inside tables (commonly used in resume layouts).

### 2. Entity Extraction
Regular expressions extract email, phone, LinkedIn, and GitHub URLs. The name is heuristically taken from the top lines of the document.

### 3. Skill Extraction
The resume text is searched against a curated skills database using **word-boundary regex matching** to avoid false positives (e.g., "R" in "river"). Skills are organized into domains for field prediction.

### 4. Field Prediction
The number of skill matches per domain is counted, and the domain with the most matches is predicted as the candidate's field.

### 5. Scoring (0–100)

| Component | Max Points |
|-----------|------------|
| Email | 10 |
| Phone | 10 |
| LinkedIn | 5 |
| Objective/Summary | 8 |
| Education | 12 |
| Experience | 15 |
| Skills | 10 |
| Projects | 10 |
| Certifications | 5 |
| Length (250–1200 words) | 10 |
| GitHub | 5 |

### 6. Job Description Matching
When a JD is provided:
- Both texts are vectorized with **TF-IDF (with bigrams)**.
- **Cosine similarity** is computed to give a match percentage.
- Top TF-IDF terms from the JD that don't appear in the resume are surfaced as **missing keywords**.

## Extending the Project

Some directions to extend this for a more substantial submission:

- **Better NER**: Use spaCy's `en_core_web_sm` model for proper name/organization extraction.
- **ATS check**: Detect ATS-unfriendly elements (tables, images, columns).
- **Database**: Persist analyses in SQLite/PostgreSQL with user accounts.
- **Admin dashboard**: Show aggregate stats across all uploaded resumes.
- **Sentence-BERT**: Replace TF-IDF with semantic similarity using sentence embeddings.
- **Resume rewriter**: Use an LLM to rewrite weak bullet points.
- **Multi-language support**: Extend the skill database and parsing to other languages.

## Limitations

- Image-based PDFs (scanned resumes) won't yield text — needs OCR (Tesseract).
- Name detection is heuristic and may fail on creative layouts.
- Skill extraction is keyword-based; it won't catch synonyms or paraphrases (e.g., "ML" vs "Machine Learning" are both included, but novel phrasing won't match).

## License

For educational / final-year-project use. Customize freely.
