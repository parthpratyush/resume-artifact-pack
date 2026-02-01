# app/proof_pack.py

def build_proof_pack(projects: list) -> list:
    """
    Collect evidence links backing up claims.
    Only uses links that already exist in the profile.
    """
    proof_pack = []

    for project in projects:
        for link in project.get("links", []):
            proof_pack.append({
                "type": "project_link",
                "label": project["name"],
                "url": link,
                "supports_project_id": project["id"]
            })

    return proof_pack
