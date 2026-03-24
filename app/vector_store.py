from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
import json

def create_vector_store():
    with open("scraped_jobs.json", "r") as f:
        jobs = json.load(f)

    texts = [
        f"{job.get('title','')} {job.get('company','')} {' '.join(job.get('matched_skills', []))}"
        for job in jobs
    ]

    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

    vector_db = FAISS.from_texts(texts, embeddings)

    vector_db.save_local("jobs_index")

    print("✅ Vector DB created (FREE MODEL)")

if __name__ == "__main__":
    create_vector_store()