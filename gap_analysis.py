# gap_analysis.py

def find_missing_sections(data):
    missing = []

    if not data.projects:
        missing.append("Add Projects section")
    if not data.achievements:
        missing.append("Add Achievements")
    if len(data.skills.split(",")) < 5:
        missing.append("Add more technical skills")

    return missing