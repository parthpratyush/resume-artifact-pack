# app/project_extractor.py

def extract_projects(lines: list) -> list:
    """
    Convert project section lines into structured project objects.
    NO guessing. NO AI. NO metrics.
    """
    projects = []
    current_project = None

    for line in lines:
        # Skip header line
        if line.lower() == "projects":
            continue

        # Heuristic: short line = project title
        if len(line.split()) <= 6:
            if current_project:
                projects.append(current_project)

            current_project = {
                "name": line,
                "description_raw": "",
                "technologies": [],
                "links": []
            }
        else:
            if current_project:
                current_project["description_raw"] += line + " "

    if current_project:
        projects.append(current_project)

    return projects
