import io
import re
import pandas as pd
import streamlit as st
from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from utils import (
    extract_text_from_file,
    extract_skills,
    clean_text,
    rank_candidates,
    SKILLS,
)

st.set_page_config(page_title="Resume Screening & Candidate Recommendation", page_icon="📄", layout="wide")

st.title("📄 Resume Screening & Candidate Recommendation System")
st.caption("NLP-based resume parsing, skill extraction, similarity analysis, and candidate ranking")

with st.sidebar:
    st.header("Supported Skills")
    st.write(", ".join(SKILLS))

tab1, tab2 = st.tabs(["🔎 Screen Resumes", "📊 Demo Dataset"])

with tab1:
    st.subheader("1. Enter Job Description")
    job_description = st.text_area(
        "Paste the job description here",
        height=220,
        placeholder="Example: Looking for a Python developer with SQL, machine learning, pandas and scikit-learn experience..."
    )

    st.subheader("2. Upload Resumes")
    uploaded_files = st.file_uploader(
        "Upload PDF, DOCX or TXT resumes",
        type=["pdf", "docx", "txt"],
        accept_multiple_files=True
    )

    if st.button("🚀 Screen Candidates", type="primary", use_container_width=True):
        if not job_description.strip():
            st.error("Please enter a job description.")
        elif not uploaded_files:
            st.error("Please upload at least one resume.")
        else:
            candidates = []
            for file in uploaded_files:
                try:
                    text = extract_text_from_file(file)
                    candidates.append({
                        "Candidate": file.name,
                        "Resume Text": text,
                    })
                except Exception as exc:
                    st.warning(f"Could not read {file.name}: {exc}")

            if candidates:
                results = rank_candidates(job_description, candidates)
                st.session_state["results"] = results
                st.success(f"Successfully screened {len(results)} candidate(s).")

    if "results" in st.session_state:
        st.subheader("🏆 Candidate Ranking")
        results = st.session_state["results"]

        display = results[["Rank", "Candidate", "Similarity Score", "Skill Match", "Final Score", "Matched Skills", "Missing Skills"]].copy()
        display["Similarity Score"] = display["Similarity Score"].map(lambda x: f"{x:.1f}%")
        display["Skill Match"] = display["Skill Match"].map(lambda x: f"{x:.1f}%")
        display["Final Score"] = display["Final Score"].map(lambda x: f"{x:.1f}%")
        st.dataframe(display, use_container_width=True, hide_index=True)

        st.subheader("📌 Candidate Details")
        for _, row in results.iterrows():
            with st.expander(f"#{int(row['Rank'])} — {row['Candidate']} — {row['Final Score']:.1f}%"):
                c1, c2 = st.columns(2)
                with c1:
                    st.write("**Matched Skills:**", ", ".join(row["Matched Skills"]) or "None")
                with c2:
                    st.write("**Missing Skills:**", ", ".join(row["Missing Skills"]) or "None")
                st.progress(min(max(float(row["Final Score"]) / 100, 0), 1))
                st.write(f"**NLP Similarity:** {row['Similarity Score']:.1f}%")
                st.write(f"**Skill Match:** {row['Skill Match']:.1f}%")

        csv = results.to_csv(index=False).encode("utf-8")
        st.download_button(
            "⬇️ Download Ranking CSV",
            data=csv,
            file_name="candidate_ranking.csv",
            mime="text/csv"
        )

with tab2:
    st.subheader("Demo Dataset")
    demo_path = Path("sample_data/resumes.csv")
    if demo_path.exists():
        demo = pd.read_csv(demo_path)
        st.dataframe(demo, use_container_width=True, hide_index=True)
    else:
        st.info("Demo dataset not found.")

st.divider()
st.caption("Educational internship project — NLP + TF-IDF + cosine similarity + skill matching")
