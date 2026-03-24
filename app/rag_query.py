from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
import json
from openai import OpenAI
import os

# -------------------- LOAD EMBEDDINGS --------------------
embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

# -------------------- LOAD VECTOR DB --------------------
db = FAISS.load_local("jobs_index", embeddings, allow_dangerous_deserialization=True)

# -------------------- LOAD RESUME --------------------
with open("student_profile.json") as f:
    profile = json.load(f)

# -------------------- EXTRACT SKILLS (FIXED) --------------------
student = profile.get("student_profile", {})
skills = student.get("skills", {})

all_skills = []

if isinstance(skills, dict):
    for v in skills.values():
        all_skills.extend(v)
elif isinstance(skills, list):
    all_skills = skills

resume_text = " ".join(all_skills)

print("🔍 Querying jobs for:", resume_text)

# -------------------- RETRIEVE JOBS (RAG) --------------------
results = db.similarity_search(resume_text, k=5)

print("\n🎯 TOP MATCHED JOBS + AI ANALYSIS:\n")

# -------------------- INIT OPENAI (SAFE CHECK) --------------------
api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    print("⚠️ OPENAI_API_KEY not set. Skipping AI analysis...\n")
    use_ai = False
else:
    client = OpenAI()
    use_ai = True

final_results = []

# -------------------- PROCESS RESULTS --------------------
for i, r in enumerate(results):
    job_text = r.page_content

    print(f"\n🧾 Job {i+1}: {job_text}")

    job_data = {
        "job": job_text
    }

    # -------------------- AI ANALYSIS --------------------
    if use_ai:
        try:
            prompt = f"""
            Candidate skills: {resume_text}

            Job: {job_text}

            Do the following:
            1. Explain why this job matches the candidate
            2. Give a match score out of 100
            3. List missing skills
            4. Suggest how to improve chances
            """

            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[{"role": "user", "content": prompt}]
            )

            analysis = response.choices[0].message.content

            print("\n🔥 AI Analysis:")
            print(analysis)

            job_data["analysis"] = analysis

        except Exception as e:
            print("❌ AI Error:", e)
            job_data["analysis"] = "Error generating AI analysis"

    final_results.append(job_data)

# -------------------- SAVE OUTPUT --------------------
with open("ai_results.json", "w") as f:
    json.dump(final_results, f, indent=2)

print("\n✅ Results saved to ai_results.json")