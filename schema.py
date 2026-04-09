# backend/app/models/schema.py

from pydantic import BaseModel

class ResumeInput(BaseModel):
    name: str
    email: str
    degree: str
    marks: str
    skills: str
    tools: str
    experience: str
    projects: str
    achievements: str
    job_description: str