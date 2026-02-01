import re

def clean_text(t: str) -> str:
    return re.sub(r"\s+", " ", t).strip()

def normalize_student_profile(raw):
    # -------- EDUCATION --------
    education = []
    edu_block = {}

    for e in raw.get("education", []):
        text = clean_text(e.get("raw_text", ""))

        if "IndianInstituteofTechnology" in text or "IIT" in text:
            edu_block["institution"] = "Indian Institute of Technology (ISM) Dhanbad"

        if "BachelorofTechnology" in text:
            edu_block["degree"] = "Bachelor of Technology"

        if "EnvironmentalEngineering" in text:
            edu_block["field"] = "Environmental Engineering"

        if "CGPA" in text or "GPA" in text:
            edu_block["gpa"] = text.split("CGPA:")[-1].split(")")[0]

        if "ExpectedJune2028" in text or "2028" in text:
            edu_block["end_year"] = 2028

    if edu_block:
        edu_block["start_year"] = 2024
        education.append(edu_block)

    # -------- PROJECTS --------
    projects = []
    bullets = {}

    current_project = None

    for p in raw.get("projects", []):
        name = clean_text(p.get("name", ""))

        if not name or name == "•":
            continue

        if "|" in name or "–" in name:
            current_project = name.split("|")[0].split("–")[0].strip()
            projects.append({"name": current_project, "highlights": []})
            bullets[current_project] = []
            continue

        if current_project:
            projects[-1]["highlights"].append(name)
            bullets[current_project].append(name)

    return {
        "student_profile": {
            "education": education,
            "projects": projects,
            "skills": raw.get("skills", {}),
            "constraints": raw.get("constraints", {})
        },
        "bullet_bank": bullets
    }
