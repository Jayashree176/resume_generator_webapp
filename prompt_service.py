# prompt_service.py
def build_prompt(data):
    return f"""
You are an expert resume writer.

Return ONLY valid JSON (no extra text):

{{
  "resume": "full professional resume",
  "improvements": "list of missing or weak areas",
  "keywords": "important ATS keywords"
}}

User Data:
Name: {data.name}
Email: {data.email}
Degree: {data.degree}
Marks: {data.marks}
Skills: {data.skills}
Tools: {data.tools}
Experience: {data.experience}
Projects: {data.projects}
Achievements: {data.achievements}

Job Description:
{data.job_description}
"""