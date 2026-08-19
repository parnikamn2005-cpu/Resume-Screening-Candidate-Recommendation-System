# Project Documentation
## Resume Screening & Candidate Recommendation System

### 1. Introduction

Recruiters may receive a large number of resumes for a single job opening. Manually comparing every resume with a job description can be slow and inconsistent.

This project provides an NLP-based recruitment assistant that parses resumes, identifies skills, measures resume/job-description similarity, and ranks candidates.

### 2. Objectives

- Automate basic resume text extraction.
- Extract relevant technical skills.
- Compare resumes with a supplied job description.
- Rank candidates according to relevance.
- Provide an interactive interface for screening.
- Allow recruiters to download screening results.

### 3. Methodology

#### Step 1 — Resume Parsing
The application accepts PDF, DOCX and TXT files and extracts their text.

#### Step 2 — Text Preprocessing
Text is converted to lowercase and whitespace is normalized.

#### Step 3 — Skill Extraction
A predefined technical-skill vocabulary is searched in the job description and resumes.

#### Step 4 — NLP Similarity
TF-IDF converts the job description and resumes into numerical vectors. Cosine similarity measures how similar each resume is to the job description.

#### Step 5 — Candidate Ranking
The final score combines:
- 70% NLP similarity
- 30% explicit skill match

Candidates are sorted from highest to lowest final score.

### 4. Output

The application displays:
- Candidate rank
- NLP similarity score
- Skill-match percentage
- Final score
- Matched skills
- Missing skills

### 5. Tools and Libraries

Python, Streamlit, Pandas, Scikit-learn, PyPDF and python-docx.

### 6. Future Enhancements

- Use transformer embeddings such as BERT/Sentence-BERT.
- Add experience and education extraction.
- Support more resume formats.
- Add recruiter login and database storage.
- Add fairness/bias auditing.
- Add model evaluation against a labelled recruitment dataset.

### 7. Conclusion

The project demonstrates how NLP and machine-learning similarity techniques can be used to automate an initial stage of recruitment and candidate recommendation.
