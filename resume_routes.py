from fastapi import APIRouter
from app.models.schema import ResumeInput
import json
import os

from app.services.llm_service import generate_content
from app.services.prompt_service import build_prompt
from app.services.ats_service import calculate_ats_score
from app.services.gap_analysis import find_missing_sections
from app.services.doc_generator import generate_doc

router = APIRouter()


@router.post("/generate")
def generate_resume(data: ResumeInput):
    prompt = build_prompt(data)
    
    raw_output = generate_content(prompt)

    # ✅ Handle LLM failure
    if not raw_output:
        return {
            "resume": "LLM failed to generate response",
            "ats_score": 0,
            "missing": [],
            "improvements": "Check API key or model",
            "keywords": ""
        }

    # ✅ Safe JSON parsing
    try:
        parsed = json.loads(raw_output)
    except Exception as e:
        print("RAW OUTPUT:", raw_output)
        parsed = {
            "resume": raw_output,
            "improvements": "Parsing failed",
            "keywords": ""
        }

    # ✅ Safe resume extraction
    resume_text = parsed.get("resume", "No content")

    # ✅ ATS scoring
    ats_score = calculate_ats_score(resume_text, data.job_description)

    # ✅ Gap analysis
    gaps = find_missing_sections(data)

    # ✅ Ensure output folder exists
    os.makedirs("outputs", exist_ok=True)

    # ✅ Generate DOCX
    file_path = "outputs/resume.docx"
    generate_doc(resume_text, file_path)

    # ✅ Final response (ALWAYS JSON)
    return {
        "resume": resume_text,
        "ats_score": ats_score,
        "missing": gaps,
        "improvements": parsed.get("improvements"),
        "keywords": parsed.get("keywords")
    }