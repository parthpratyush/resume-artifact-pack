# app/profile_builder.py

from datetime import datetime
import uuid


def _id(prefix: str) -> str:
    return f"{prefix}_{uuid.uuid4().hex[:8]}"


def build_student_profile(sections: dict, projects: list, skills: dict) -> dict:
    """
    Build the canonical Student Profile.
    Facts only. No inference. No AI.
    """

    education = []
    for line in sections.get("education", []):
        education.append({
            "id": _id("edu"),
            "raw_text": line
        })

    structured_projects = []
    for p in projects:
        structured_projects.append({
            "id": _id("proj"),
            "name": p["name"],
            "description_raw": p["description_raw"].strip(),
            "technologies": p["technologies"],
            "links": p["links"]
        })

    student_profile = {
        "education": education,
        "projects": structured_projects,
        "skills": skills,
        "constraints": {
            "locations_allowed": [],
            "visa_status": None,
            "earliest_start_date": None,
            "employment_types": []
        },
        "generated_at": datetime.utcnow().isoformat()
    }

    return student_profile
