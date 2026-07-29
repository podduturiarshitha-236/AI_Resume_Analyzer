import plotly.express as px
import pandas as pd
from roadmap import find_missing_skills, generate_roadmap
from job_matcher import match_jobs
from skill_extractor import extract_skills
from text_cleaner import clean_text
from resume_parser import extract_pdf_text, extract_docx_text
import streamlit as st

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)

st.title("📄 AI Resume Analyzer and Job Recommendation System")

st.write("Upload your resume to get AI-powered job recommendations.")

uploaded_file = st.file_uploader(
    "Choose your Resume",
    type=["pdf", "docx"]
)

if uploaded_file is not None:
    st.success("✅ Resume uploaded successfully!")

    st.write("### File Details")
    st.write("**File Name:**", uploaded_file.name)
    st.write("**File Type:**", uploaded_file.type)
    st.write("**File Size:**", round(uploaded_file.size / 1024, 2), "KB")

    # Extract text from the uploaded file
    if uploaded_file.type == "application/pdf":
        resume_text = extract_pdf_text(uploaded_file)
    else:
        resume_text = extract_docx_text(uploaded_file)

    st.subheader("Extracted Resume Text")
    st.text_area("Resume Content", resume_text, height=300)
    # Clean the extracted text
    cleaned_text = clean_text(resume_text)

    st.subheader("Cleaned Resume Text")
    st.text_area("Cleaned Text", cleaned_text, height=300)
    skills = extract_skills(cleaned_text)  

    st.subheader("Extracted Skills")

    if skills:
        for skill in skills:
            st.write("✅", skill.title())
    else:
        st.warning("No skills found.")
    job_results = match_jobs(skills)

    st.subheader("🎯 Job Recommendations")

    for job in job_results:
        st.write(f"**{job['Job Role']}** : {job['Score']}% Match")

    top_job = job_results[0]["Job Role"]
    if top_job == "Data Analyst":
        required = ["python", "sql", "excel", "power bi", "pandas"]

    elif top_job == "Machine Learning Engineer":
        required = ["python", "machine learning", "tensorflow", "keras", "docker"]

    elif top_job == "Python Developer":
        required = ["python", "flask", "fastapi", "git", "github"]

    elif top_job == "AI Engineer":
        required = ["python", "artificial intelligence", "deep learning", "tensorflow"]

    else:
        required = []

    missing = find_missing_skills(skills, required)

    st.subheader("❌ Missing Skills")

    if missing:
        for skill in missing:
            st.write("❌", skill.title())
    else:
        st.success("Congratulations! No skills are missing.")

    roadmap = generate_roadmap(missing)

    st.subheader("📚 Learning Roadmap")

    if roadmap:
        for step in roadmap:
            st.write(step)
    else:
        st.success("🎉 You already have all the required skills!")
    st.subheader("📊 Job Match Chart")

    chart_data = pd.DataFrame(job_results)

    fig = px.bar(
        chart_data,
        x="Job Role",
        y="Score",
        title="Job Match Percentage"
   )

    st.plotly_chart(fig, use_container_width=True)
    st.subheader("📥 Download Report")

    report = pd.DataFrame({
        "Extracted Skills": [", ".join(skills)],
        "Recommended Job": [job_results[0]["Job Role"]],
        "Match Score": [f"{job_results[0]['Score']}%"],
        "Missing Skills": [", ".join(missing)],
        "Learning Roadmap": [" | ".join(roadmap)]
    })

    csv = report.to_csv(index=False)

    st.download_button(
        label="📄 Download Report",
        data=csv,
        file_name="AI_Resume_Report.csv",
        mime="text/csv"
    )