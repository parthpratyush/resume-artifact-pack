from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings

def get_jobs(resume_text):
    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
    db = FAISS.load_local("jobs_index", embeddings, allow_dangerous_deserialization=True)

    results = db.similarity_search(resume_text, k=5)

    jobs = []
    for r in results:
        text = r.page_content

        # 🔥 Clean text
        text = text.replace("with verification", "")
        text = " ".join(text.split())  # remove extra spaces

        jobs.append(text)

    return jobs