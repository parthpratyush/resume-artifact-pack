# 🤖 Autonomous Job Search & Auto-Apply AI Agent

> Transforming resumes into **intelligent job search, ranking, and automated application workflows** using AI.

---

## 🚀 Overview

This project is a **fully autonomous AI system** that:

* Parses a resume into structured data
* Scrapes real job listings
* Uses **RAG (Retrieval-Augmented Generation)** for intelligent job matching
* Ranks opportunities based on skill alignment
* Generates personalized applications
* Simulates autonomous job application workflows

💡 Built as part of a **GenAI-focused hackathon**, this system demonstrates **agentic AI**, not just static prediction.

---

## 🧠 System Architecture

```
Resume → Parser → Structured Profile → Job Scraper → Job Dataset
       → Vector DB (FAISS) → RAG Retrieval → AI Agent
       → Decision Engine → Application Generator → Action Tool
```

---

## ⚙️ Tech Stack

### 🔹 Backend

* Python 3.11
* FastAPI
* Uvicorn

### 🔹 Resume Parsing

* pdfplumber / python-docx
* Custom NLP pipelines

### 🔹 AI / ML

* LangChain
* FAISS (Vector Database)
* HuggingFace Embeddings (MiniLM)

### 🔹 Web Scraping

* Selenium
* undetected_chromedriver
* BeautifulSoup

### 🔹 Frontend

* React (Vite)
* Tailwind CSS
* Axios

---

## 🔥 Key Features

### 📄 Resume Parsing Pipeline

* Extracts:

  * Education
  * Projects
  * Skills
* Outputs structured JSON (`student_profile.json`)

---

### 🔍 Job Scraping Engine

* Scrapes LinkedIn jobs using Selenium
* Extracts:

  * Title
  * Company
  * Description
* Matches resume skills with job requirements

---

### 🧠 RAG-Based Job Matching

* Converts job descriptions into embeddings
* Stores in FAISS vector database
* Retrieves **top semantically relevant jobs**

---

### 🤖 Autonomous AI Agent

* Suggests best career roles
* Ranks jobs using match scoring
* Selects top opportunities
* Generates personalized applications
* Executes actions via tool layer

---

### 🚀 Auto-Apply Simulation

* Applies to top jobs autonomously
* Includes:

  * Safety checks
  * Action logging
  * Multi-job execution loop

---

### 🌐 Full Stack Integration

* FastAPI backend with REST endpoints
* React frontend for visualization
* Real-time agent execution display

---

## 📡 API Endpoints

### `POST /artifact-pack`

Upload resume → returns structured profile

### `GET /run-agent`

Runs autonomous agent → returns:

* Suggested roles
* Ranked jobs
* Applied jobs
* Skill gaps

---

## 📂 Project Structure

```
resume_parser/
│
├── app/
│   ├── main.py              # FastAPI entry point
│   ├── agent.py             # Autonomous AI agent
│   ├── jobs.py              # LinkedIn scraper
│   ├── vector_store.py      # FAISS DB creation
│   ├── rag_tool.py          # Retrieval logic
│   ├── apply_tool.py        # Application simulation
│   ├── ... (parsing modules)
│
├── student_profile.json     # Parsed resume
├── scraped_jobs.json        # Job dataset
├── jobs_index/              # FAISS vector DB
│
└── job_ui/                  # React frontend
```

---

## ▶️ How to Run Locally

### 1️⃣ Clone the repository

```bash
git clone https://github.com/your-username/your-repo.git
cd resume_parser
```

### 2️⃣ Setup environment

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 3️⃣ Run backend

```bash
uvicorn app.main:app --reload
```

### 4️⃣ Run frontend

```bash
cd job_ui
npm install
npm run dev
```

---

## 🧪 Example Workflow

1. Upload resume
2. Resume parsed → structured profile
3. Jobs scraped + indexed
4. Agent retrieves relevant jobs
5. Jobs ranked by skill match
6. Applications generated
7. Auto-apply executed

---

## 🧠 Concepts Demonstrated

* Retrieval-Augmented Generation (RAG)
* Vector Databases (FAISS)
* Agentic AI (Decision + Action systems)
* Web scraping & automation
* Full-stack AI system design

---

## 🏆 Why This Project Stands Out

✔ End-to-end AI pipeline
✔ Real-world data integration
✔ Autonomous decision-making
✔ Modular and scalable architecture
✔ Production-style system design

---

## ⚠️ Notes

* LinkedIn scraping is used for educational/demo purposes
* For deployment, pre-scraped datasets are recommended
* Auto-apply is simulated for safety and compliance

---

## 🚀 Future Improvements

* Real job API integration
* Multi-agent workflows
* Feedback learning loop
* Personalized career recommendations
* Deployment at scale

---

## 👨‍💻 Author

**Parth Singh**

---

## ⭐ If you found this useful

Give it a ⭐ on GitHub!
