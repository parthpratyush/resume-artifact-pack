# app/section_splitter.py

SECTION_HEADERS = {
    "education": [
        "education",
        "academic background",
        "academics"
    ],
    "experience": [
        "experience",
        "work experience",
        "internship",
        "internships"
    ],
    "projects": [
        "projects",
        "personal projects",
        "academic projects"
    ],
    "skills": [
        "skills",
        "technical skills",
        "technologies"
    ]
}


def split_sections(text: str) -> dict:
    """
    Split resume text into sections based on headers.
    Deterministic. No AI. No inference.
    """
    sections = {k: [] for k in SECTION_HEADERS}
    current_section = None

    for line in text.splitlines():
        clean_line = line.strip()
        lower_line = clean_line.lower()

        if not clean_line:
            continue

        for section, headers in SECTION_HEADERS.items():
            if any(header in lower_line for header in headers):
                current_section = section
                break

        if current_section:
            sections[current_section].append(clean_line)

    return sections
