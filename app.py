# frontend/app.py

import streamlit as st
import requests

st.title("AI Resume Generator")

data = {
    "name": st.text_input("Name"),
    "email": st.text_input("Email"),
    "degree": st.text_input("Degree"),
    "marks": st.text_input("Marks"),
    "skills": st.text_area("Skills"),
    "tools": st.text_area("Tools"),
    "experience": st.text_area("Experience"),
    "projects": st.text_area("Projects"),
    "achievements": st.text_area("Achievements"),
    "job_description": st.text_area("Job Description")
}

if st.button("Generate Resume"):
    res = requests.post("http://127.0.0.1:8000/generate", json=data)
    st.write("STATUS CODE:", res.status_code)
    st.write("RAW TEXT RESPONSE:", res.text)

    try:
        output = res.json()
    except:
        st.error("Response is not JSON")
        st.stop()
    
    # Debug (IMPORTANT)
    st.write("RAW RESPONSE:", output)

    st.subheader("Resume")
    st.write(output.get("resume", "No resume generated"))

    st.subheader("ATS Score")
    st.write(output.get("ats_score", "No score available"))

    st.subheader("Missing Improvements")
    st.write(output.get("missing", "No suggestions"))

    st.subheader("AI Suggestions")
    st.write(output.get("improvements", "No improvements"))

    st.subheader("Keywords")
    st.write(output.get("keywords", "No keywords"))