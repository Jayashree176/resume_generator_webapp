# llm_service.py

import google.generativeai as genai
import os

genai.configure(api_key=os.getenv("AIzaSyAh9GrCf9MdAJ5lrjy19tPPpi9xrZXzLvg"))

model = genai.GenerativeModel("gemini-pro")

def generate_content(prompt):
    response = model.generate_content(prompt)
    return response.text