import streamlit as st
from model import get_similarity
from utils import extract_text

st.title("AI Resume Screening System")

resume_file = st.file_uploader(
    "Upload Resume",
    type="pdf",
    key="resume_upload"
)

job_description = st.text_area(
    "Paste Job Description",
    key="job_desc"
)

skills_list = [
    "python",
    "machine learning",
    "deep learning",
    "nlp",
    "sql",
    "tensorflow",
    "pytorch"
]

if resume_file and job_description:

    resume_text = extract_text(resume_file)

    if st.button("Analyze Resume", key="analyze_btn"):

        score = get_similarity(resume_text, job_description)

        st.subheader(f"Match Score: {score:.2f}%")

        if score > 80:
            st.success("Strong Match ✅")
        elif score > 60:
            st.warning("Moderate Match ⚠️")
        else:
            st.error("Weak Match ❌")

        st.subheader("Detected Skills")

        found_skills = []
        for skill in skills_list:
            if skill in resume_text.lower():
                found_skills.append(skill)

        if found_skills:
            for skill in found_skills:
                st.write("•", skill)
        else:
            st.write("No major skills detected")

        st.subheader("Missing Skills")

        missing_skills = []
        for skill in skills_list:
            if skill in job_description.lower() and skill not in resume_text.lower():
                missing_skills.append(skill)

        if missing_skills:
            for skill in missing_skills:
                st.write("•", skill)
        else:
            st.write("No major skills missing 🎉")