# Company Policy Assistant
### STAT 5350 – Applied Deep Learning | Final Project

---

## What It Does

A multimodal AI assistant that lets employees ask natural language questions about company policies and get answers grounded exclusively in the actual policy documents. Users can optionally upload a workplace image (e.g., a photo of a desk setup, a safety situation, or a scanned form) and the model will analyze the image alongside the policy text to give a compliance-aware response. The app also generates a formal HR email based on the retrieved policy guidance.

---

## Project Components

This project satisfies all four required components:

### Generative AI Component — Prompt-Engineered Workflow
After retrieving the relevant policy, the app runs a second generation step in `generator.py` that produces a formal HR email response. The prompt is engineered with a specific role ("HR communications specialist"), constraints (only use retrieved policy content, no outside knowledge), and a fixed output format (email starting with "Dear Employee," ending with "HR Department"). This is a multi-step text generation workflow built on GPT-4o.

### Multimodal Component — Image + Text Pipeline / Visual Question Answering
Users can upload a workplace image alongside their question (e.g., a photo of a desk, a safety situation, or a scanned form). The image is sent to GPT-4o Vision in `vision.py`, which analyzes it for policy-relevant details. The resulting description is injected as context into the RAG query — combining visual understanding with document retrieval in a single pipeline. Example: upload a photo of a workstation and ask "Does this comply with our ergonomics policy?"

### Deployment Component — Streamlit Interface + Docker Container
The app is deployed as a Streamlit web interface (`app.py`) with a clean two-column layout — policy upload and controls in the sidebar, Q&A and responses in the main panel. A `Dockerfile` is included to containerize the entire application for consistent deployment across environments. Run with `docker build` and `docker run` — no local setup required beyond the API key.

### RAG Component — Knowledge Base Chatbot / Enterprise Document Search
Company policy PDFs are ingested into an OpenAI vector store at runtime (`rag.py`). When a user asks a question, the `file_search` tool performs semantic retrieval across all uploaded documents and grounds the model's answer exclusively in those documents. The system prompt enforces that the model says "I don't know" if the answer isn't in the policies — preventing hallucination. This is a fully functional enterprise document search and retrieval-augmented assistant.

---

## Core Component: NLP / LLM Application + Search / Retrieval System

This project also satisfies two of the three core component types:

### 1. NLP / LLM Application
- **Document Q&A system** — employees ask free-text questions and receive answers grounded in company policy PDFs
- Uses a **RAG pipeline** so the model only answers from the uploaded documents, not from general training knowledge
- **Prompt-engineered workflow** — a formal HR email is generated as a second pass after the policy answer is retrieved
- Built on **GPT-4o** via the OpenAI API

### 2. Search / Retrieval System
- Policy PDFs are ingested into an **OpenAI vector store** at runtime
- Questions are answered using **vector database retrieval** (file_search tool) — the model searches semantically across all uploaded documents
- The system cites which document the answer came from, enabling **document ranking and grounding**

---

## Project Architecture

```
User Question + Optional Image
        │
        ▼
[Vision Module]          ← GPT-4o analyzes uploaded image (if provided)
        │
        ▼
[RAG Module]             ← Retrieves relevant chunks from policy vector store
        │
        ▼
[Generator Module]       ← Produces formal HR email response
        │
        ▼
[Streamlit UI]           ← Displays policy answer + formal email
```

---

## File Structure

```
final_project/
├── app.py                  # Streamlit frontend
├── rag.py                  # Vector store creation + policy retrieval
├── vision.py               # GPT-4o image analysis
├── generator.py            # Formal HR email generation
├── requirements.txt
├── Dockerfile
├── .env                    # API keys (not committed)
├── policies/               # Drop company policy PDFs here
│   ├── employee_handbook.pdf
│   ├── remote_work_policy.pdf
│   ├── safety_policy.pdf
│   └── benefits_guide.pdf
└── create_sample_policies.py   # Script to regenerate sample PDFs
```

---

## How to Run

**1. Set up environment**
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

**2. Configure API key**
```bash
cp .env.example .env
# Add your OpenAI API key to .env
```

**3. Launch the app**
```bash
streamlit run app.py
```

**4. In the browser**
- Click **"Build / Refresh Vector Store"** in the sidebar to ingest the policy PDFs
- Type a question (e.g., *"How many vacation days do I get?"*)
- Optionally upload a workplace image for compliance analysis
- Toggle the formal HR email checkbox to generate a professional response

---

## Run with Docker

```bash
docker build -t policy-assistant .
docker run -p 8501:8501 --env-file .env policy-assistant
```

---

## Technologies Used

| Component | Technology |
|---|---|
| LLM | GPT-4o (OpenAI) |
| RAG / Vector Store | OpenAI file_search API |
| Vision / Multimodal | GPT-4o Vision |
| Frontend | Streamlit |
| Deployment | Docker |
| Environment | Python venv + dotenv |

---

## Example Questions to Try

- *"How many vacation days do I get in my first year?"*
- *"What is the remote work security policy?"*
- *"How much does the company match on 401k contributions?"*
- *"What should I do if I witness a safety hazard?"*
- *"Can I carry over unused vacation days?"*

Upload a photo of your desk and ask: *"Does my workspace comply with the ergonomics policy?"*
