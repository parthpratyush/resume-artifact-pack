from resume_loader import load_resume
from section_splitter import split_sections
from project_extractor import extract_projects
from skill_extractor import extract_skills
from profile_builder import build_student_profile
from bullet_bank import build_bullet_bank
from answer_library import build_answer_library
from proof_pack import build_proof_pack
import json

# Load resume
text = load_resume("data/sample_resume.txt")

# Split sections
sections = split_sections(text)

# Extract entities
projects_raw = extract_projects(sections["projects"])
skills = extract_skills(text)

# Build student profile
student_profile = build_student_profile(sections, projects_raw, skills)

# Build artifact pack components
bullet_bank = build_bullet_bank(student_profile["projects"])
answer_library = build_answer_library(student_profile["constraints"])
proof_pack = build_proof_pack(student_profile["projects"])

# Final artifact pack
artifact_pack = {
    "student_profile": student_profile,
    "bullet_bank": bullet_bank,
    "answer_library": answer_library,
    "proof_pack": proof_pack
}

print("\n====== FINAL ARTIFACT PACK ======\n")
print(json.dumps(artifact_pack, indent=2))
