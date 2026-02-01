from app.schema import empty_artifact_pack

def fill_fixed_schema(clean_data: dict) -> dict:
    result = empty_artifact_pack()

    sp = result["student_profile"]
    clean_sp = clean_data.get("student_profile", {})

    # Education
    if clean_sp.get("education"):
        sp["education"] = clean_sp["education"]

    # Projects
    if clean_sp.get("projects"):
        sp["projects"] = clean_sp["projects"]

    # Skills
    if clean_sp.get("skills"):
        sp["skills"] = clean_sp["skills"]

    # Constraints
    if clean_sp.get("constraints"):
        sp["constraints"] = clean_sp["constraints"]

    # Bullet bank
    if clean_data.get("bullet_bank"):
        result["bullet_bank"] = clean_data["bullet_bank"]

    return result
