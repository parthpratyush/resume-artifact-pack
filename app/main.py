# app/main.py

from fastapi import FastAPI, UploadFile, File
import tempfile
import os
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware

# ✅ EXISTING IMPORTS
from app.resume_loader import load_resume
from app.section_splitter import split_sections
from app.project_extractor import extract_projects
from app.skill_extractor import extract_skills
from app.profile_builder import build_student_profile
from app.bullet_bank import build_bullet_bank
from app.answer_library import build_answer_library
from app.proof_pack import build_proof_pack
from app.normalizer import normalize_student_profile
from app.fill_schema import fill_fixed_schema

# 🔥 NEW IMPORT (ADD THIS)
from app.agent import run_agent_api


app = FastAPI(title="Student Artifact Pack Generator")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5174", "http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# =========================
# ✅ EXISTING ENDPOINT
# =========================
@app.post("/artifact-pack")
async def generate_artifact_pack(resume: UploadFile = File(...)):
    suffix = os.path.splitext(resume.filename)[1]
    with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
        tmp.write(await resume.read())
        temp_path = tmp.name

    try:
        text = load_resume(temp_path)
        sections = split_sections(text)
        projects_raw = extract_projects(sections["projects"])
        skills = extract_skills(text)

        student_profile = build_student_profile(
            sections, projects_raw, skills
        )

        artifact_pack = {
            "student_profile": student_profile,
            "bullet_bank": build_bullet_bank(student_profile["projects"]),
            "answer_library": build_answer_library(student_profile["constraints"]),
            "proof_pack": build_proof_pack(student_profile["projects"]),
        }

        clean = normalize_student_profile(artifact_pack["student_profile"])
        final_output = fill_fixed_schema({
            "student_profile": clean["student_profile"],
            "bullet_bank": clean["bullet_bank"]
        })
        final_output["answer_library"] = artifact_pack["answer_library"]
        final_output["proof_pack"] = artifact_pack["proof_pack"]

        import json
        BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        OUTPUT_FILE = os.path.join(BASE_DIR, "student_profile.json")

        with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
            json.dump(final_output, f, indent=4, ensure_ascii=False)

        print(f"✅ student_profile.json written to: {OUTPUT_FILE}")

        return final_output

    finally:
        os.remove(temp_path)


# =========================
# 🔥 NEW AGENT ENDPOINT
# =========================
@app.get("/run-agent")
def run_agent():
    """
    Runs the autonomous job agent and returns structured output
    """
    return run_agent_api()