# app/bullet_bank.py

def build_bullet_bank(projects: list) -> dict:
    """
    Create reusable bullets tied to project IDs.
    No new claims. No metrics.
    """
    bullet_bank = {}

    for project in projects:
        bullets = []

        if project["description_raw"]:
            bullets.append({
                "bullet_text": project["description_raw"].strip(),
                "source_project_id": project["id"]
            })

        bullet_bank[project["id"]] = bullets

    return bullet_bank
