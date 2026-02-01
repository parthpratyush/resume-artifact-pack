# app/main.py

from fastapi import FastAPI, UploadFile, File
import tempfile
import os

from app.resume_loader import load_resume
from app.section_splitter import split_sections
from app.project_extractor import extract_projects
from app.skill_extractor import extract_skills
from app.profile_builder import build_student_profile
from app.bullet_bank import build_bullet_bank
from app.answer_library import build_answer_library
from app.proof_pack import build_proof_pack
from app.normalizer import normalize_student_profile
from app.normalizer import normalize_student_profile
from app.fill_schema import fill_fixed_schema


app = FastAPI(title="Student Artifact Pack Generator")


@app.post("/artifact-pack")
async def generate_artifact_pack(resume: UploadFile = File(...)):
    # Save uploaded file temporarily
    suffix = os.path.splitext(resume.filename)[1]
    with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
        tmp.write(await resume.read())
        temp_path = tmp.name

    try:
        # Core pipeline (your existing logic)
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

        return final_output


        

    finally:
        os.remove(temp_path)
