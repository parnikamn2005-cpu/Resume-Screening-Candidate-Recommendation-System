# Resume Screening & Candidate Recommendation System

## Internship Task 4 — Kinetrexa Software Pvt. Ltd.

This project implements an intelligent recruitment system that:
- Parses resumes
- Extracts candidate skills
- Uses NLP to compare resumes with a job description
- Calculates similarity using TF-IDF and cosine similarity
- Ranks candidates
- Provides a recommendation-style screening dashboard

## Features

1. Resume Parsing — PDF, DOCX and TXT
2. Natural Language Processing (NLP)
3. Skill Extraction
4. Similarity Analysis
5. Candidate Ranking
6. Recommendation Engine
7. Interactive Streamlit Web Application
8. CSV result download
9. Demo dataset

## Technology Stack

- Python
- Streamlit
- Pandas
- Scikit-learn
- TF-IDF
- Cosine Similarity
- PyPDF
- python-docx

## Project Workflow

Job Description
        ↓
Text Cleaning
        ↓
Skill Extraction
        ↓
Resume Parsing
        ↓
TF-IDF Vectorization
        ↓
Cosine Similarity
        ↓
Skill Match Score
        ↓
Final Candidate Score
        ↓
Candidate Ranking

## Scoring

Final Score = 70% × NLP Similarity + 30% × Skill Match

This makes the system consider both overall resume/job-description relevance and explicit required skills.

## Installation

```bash
pip install -r requirements.txt
```

## Run

```bash
streamlit run app.py
```

The application will open in the browser.

## Demo

A sample dataset is available at:

`sample_data/resumes.csv`

For a live demonstration, enter a job description such as:

> We are looking for a Python Machine Learning developer with SQL, Pandas, NumPy, Scikit-learn and Git experience.

Then upload resumes in PDF, DOCX or TXT format.

## Project Structure

```text
resume_screening_candidate_recommendation/
│
├── app.py
├── utils.py
├── requirements.txt
├── README.md
├── sample_data/
│   └── resumes.csv
└── notebooks/
    └── resume_screening_demo.ipynb
```

## Internship Deliverables Covered

- Public GitHub Repository — ready to upload
- Source Code — included
- Working Web Application — Streamlit app included
- README Documentation — included
- Project Documentation — included in README
- Demo Dataset — included

## Note

This is an educational screening system. It should support recruiters rather than make final hiring decisions. It does not use protected personal attributes for ranking.
