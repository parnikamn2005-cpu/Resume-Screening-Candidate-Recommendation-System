import io
import re
from pathlib import Path

import pandas as pd
from pypdf import PdfReader
from docx import Document
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

SKILLS = [
    "python", "java", "c", "c++", "javascript", "typescript",
    "html", "css", "react", "node.js", "django", "flask",
    "sql", "mysql", "postgresql", "mongodb",
    "machine learning", "deep learning", "nlp", "natural language processing",
    "tensorflow", "pytorch", "scikit-learn", "pandas", "numpy",
    "matplotlib", "seaborn", "git", "github", "docker",
    "aws", "azure", "gcp", "rest api", "api",
    "data analysis", "data science", "computer vision",
    "power bi", "excel", "tableau"
]

def clean_text(text):
    text = str(text).lower()
    text = re.sub(r"\s+", " ", text)
    return text.strip()

def extract_text_from_file(uploaded_file):
    name = uploaded_file.name.lower()
    data = uploaded_file.read()

    if name.endswith(".pdf"):
        reader = PdfReader(io.BytesIO(data))
        return "\n".join(page.extract_text() or "" for page in reader.pages)

    if name.endswith(".docx"):
        doc = Document(io.BytesIO(data))
        return "\n".join(p.text for p in doc.paragraphs)

    if name.endswith(".txt"):
        return data.decode("utf-8", errors="ignore")

    raise ValueError("Unsupported file format.")

def extract_skills(text):
    text = clean_text(text)
    found = []
    for skill in SKILLS:
        pattern = r"(?<!\w)" + re.escape(skill.lower()) + r"(?!\w)"
        if re.search(pattern, text):
            found.append(skill)
    return sorted(set(found))

def rank_candidates(job_description, candidates):
    job_text = clean_text(job_description)
    job_skills = set(extract_skills(job_text))

    documents = [job_text] + [clean_text(c["Resume Text"]) for c in candidates]
    vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2))
    matrix = vectorizer.fit_transform(documents)
    similarities = cosine_similarity(matrix[0:1], matrix[1:]).flatten()

    rows = []
    for candidate, similarity in zip(candidates, similarities):
        resume_skills = set(extract_skills(candidate["Resume Text"]))
        matched = sorted(job_skills & resume_skills)
        missing = sorted(job_skills - resume_skills)
        skill_match = (len(matched) / len(job_skills) * 100) if job_skills else 0
        similarity_score = float(similarity * 100)

        # 70% semantic/text similarity + 30% explicit skill match
        final_score = 0.70 * similarity_score + 0.30 * skill_match

        rows.append({
            "Candidate": candidate["Candidate"],
            "Similarity Score": similarity_score,
            "Skill Match": skill_match,
            "Final Score": final_score,
            "Matched Skills": matched,
            "Missing Skills": missing,
        })

    result = pd.DataFrame(rows).sort_values("Final Score", ascending=False).reset_index(drop=True)
    result.insert(0, "Rank", range(1, len(result) + 1))
    return result
