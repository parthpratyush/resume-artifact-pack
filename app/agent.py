import json
import os
from app.rag_tool import get_jobs
from app.apply_tool import apply_to_job

# -------------------- LOAD PROFILE --------------------
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROFILE_PATH = os.path.join(BASE_DIR, "student_profile.json")

with open(PROFILE_PATH) as f:
    profile = json.load(f)

student = profile.get("student_profile", {})
skills = student.get("skills", {})

all_skills = []

if isinstance(skills, dict):
    for v in skills.values():
        all_skills.extend(v)
elif isinstance(skills, list):
    all_skills = skills

skills_set = set([s.lower() for s in all_skills])
resume_text = " ".join(all_skills)

# -------------------- ROLE SUGGESTION --------------------
def suggest_roles(skills):
    roles = []

    if "python" in skills:
        roles.append("Backend Developer")

    if "docker" in skills or "aws" in skills:
        roles.append("DevOps Engineer")

    if "c++" in skills or "c" in skills:
        roles.append("Systems Engineer")

    if "python" in skills:
        roles.append("Machine Learning Engineer")

    return list(set(roles))


# -------------------- MISSING SKILLS --------------------
def missing_skills(skills):
    important = ["kubernetes", "system design", "aws", "react", "databases"]
    return [s for s in important if s not in skills]


# -------------------- MATCH SCORE --------------------
def match_score(resume_skills, job_text):
    score = 0
    for skill in resume_skills:
        if skill in job_text.lower():
            score += 1
    return round((score / len(resume_skills)) * 100, 2)


# -------------------- MATCH EXPLANATION --------------------
def explain_match(resume_skills, job_text):
    return [s for s in resume_skills if s in job_text.lower()]


# -------------------- GENERATE APPLICATION --------------------
def generate_application(job, matched_skills):
    return f"""
Subject: Application for {job}

Dear Hiring Manager,

I am excited to apply for this role. My experience with {", ".join(matched_skills)} aligns well with the requirements.

I have worked on real-world projects involving backend systems, AI, and scalable applications, and I am eager to contribute.

Looking forward to your response.

Best regards,  
Candidate
"""


# -------------------- SAFETY CHECK --------------------
def safety_check(application_text):
    forbidden = ["fake", "lie", "false claim"]

    for word in forbidden:
        if word in application_text.lower():
            return False

    return True


# -------------------- MEMORY LOG --------------------
def log_application(job):
    log_file = os.path.join(BASE_DIR, "applied_jobs.json")

    data = []
    if os.path.exists(log_file):
        with open(log_file) as f:
            data = json.load(f)

    data.append({
        "job": job,
        "status": "applied"
    })

    with open(log_file, "w") as f:
        json.dump(data, f, indent=2)


# =========================
# 🔥 MAIN AGENT FUNCTION (API)
# =========================
def run_agent_api():
    roles = suggest_roles(skills_set)
    missing = missing_skills(skills_set)

    jobs = get_jobs(resume_text)

    scored_jobs = []

    # 🧠 Score jobs
    for j in jobs:
        score = match_score(skills_set, j)
        matched = explain_match(skills_set, j)

        scored_jobs.append({
            "job": j,
            "score": score,
            "matched": matched
        })

    # 🔥 Rank
    scored_jobs = sorted(scored_jobs, key=lambda x: x["score"], reverse=True)

    TOP_K = 3
    top_jobs = scored_jobs[:TOP_K]

    applied = []

    # 🚀 Autonomous loop
    for job_data in top_jobs:
        application = generate_application(job_data["job"], job_data["matched"])

        if safety_check(application):
            apply_to_job(job_data["job"], application)
            log_application(job_data["job"])

            applied.append({
                "job": job_data["job"],
                "score": job_data["score"],
                "matched": job_data["matched"],
                "status": "applied"
            })
    
    steps = [
    "📄 Resume loaded",
    "🔍 Fetching jobs using RAG",
    "🧠 Ranking jobs based on skills",
    "🏆 Selecting top jobs",
    "✍️ Generating applications",
    "🚀 Applying to jobs"
]


    return {
        "steps": steps,
        "roles": roles,
        "jobs": scored_jobs[:5],
        "applied": applied,
        "missing_skills": missing
    }


# =========================
# OPTIONAL CLI RUN
# =========================
def agent_run_cli():
    result = run_agent_api()

    print("\n🤖 AUTONOMOUS JOB AGENT OUTPUT:\n")

    print("🎯 Roles:")
    for r in result["roles"]:
        print(f"- {r}")

    print("\n🔥 Jobs:")
    for j in result["jobs"]:
        print(f"- {j['job']} ({j['score']}%)")

    print("\n🚀 Applied:")
    for a in result["applied"]:
        print(f"- {a['job']}")

    print("\n⚠️ Missing Skills:")
    for m in result["missing_skills"]:
        print(f"- {m}")


if __name__ == "__main__":
    agent_run_cli()