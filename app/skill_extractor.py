# app/skill_extractor.py

KNOWN_SKILLS = {
    "languages": [
        "python", "java", "c++", "c", "javascript", "typescript",
        "go", "rust", "php", "ruby"
    ],
    "frameworks": [
        "react", "node", "express", "django", "flask",
        "spring", "next", "vue"
    ],
    "tools": [
        "git", "docker", "kubernetes", "firebase",
        "aws", "gcp", "azure", "linux"
    ]
}


def extract_skills(text: str) -> dict:
    """
    Keyword-based skill extraction.
    Deterministic. Auditable. No inference.
    """
    text_lower = text.lower()
    skills_found = {k: [] for k in KNOWN_SKILLS}

    for category, skills in KNOWN_SKILLS.items():
        for skill in skills:
            if skill in text_lower:
                skills_found[category].append(skill.capitalize())

    return skills_found
