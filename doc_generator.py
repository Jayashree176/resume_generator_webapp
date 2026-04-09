# doc_generator.py

from docx import Document

def generate_doc(resume_text, filename):
    doc = Document()
    
    for line in resume_text.split("\n"):
        doc.add_paragraph(line)

    doc.save(filename)