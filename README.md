<<<<<<< HEAD
# 🔬 ResearchMate AI

ResearchMate AI is a research-paper assistant that lets users upload PDF papers, chat with them, summarize studies, compare papers, and explore potential research gaps using grounded Retrieval-Augmented Generation (RAG).

## Features

- Multiple PDF upload
- PDF text extraction with page metadata
- Semantic chunking and embeddings
- FAISS vector search
- Conversational research chat
- Follow-up questions
- Page-level source cards
- Paper summarization
- Paper comparison
- Research-gap exploration
- Hallucination guardrails
- Prompt-injection protection
- Attractive Streamlit interface

## Tech Stack

- Python
- Streamlit
- PyPDF
- Sentence Transformers
- FAISS
- Google Gemini
- python-dotenv

## Setup

### 1. Create a virtual environment

Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, run the application directly with the virtual-environment Python or use Command Prompt:

```cmd
.venv\Scripts\activate.bat
```

### 2. Install packages

```powershell
python -m pip install -r requirements.txt
```

### 3. Configure Gemini

Copy `.env.example` to `.env` and add your API key:

```text
GEMINI_API_KEY=your_key
GEMINI_MODEL=gemini-2.5-flash
```

Never commit `.env` to GitHub.

### 4. Run

```powershell
streamlit run app.py
```

Then open the local Streamlit URL shown in the terminal.

## How to use

1. Upload one or more research PDFs.
2. Click **Process Papers**.
3. Ask questions in the chat.
4. Ask follow-up questions naturally.
5. Use Quick Actions for summaries, comparisons, and research gaps.
6. Check the source cards and page numbers before using research information.

## Important limitation

This MVP extracts text from normal PDFs. Scanned/image-only PDFs need OCR, which can be added as a later feature.

## Suggested future upgrades

- OCR
- Hybrid keyword + semantic retrieval
- Reranking
- Persistent vector databases
- PDF page viewer
- Citation export (APA/IEEE/MLA)
- Research notes
- User authentication
- Research dashboard
- RAG evaluation metrics
- FastAPI backend
- Docker deployment
=======
# ResearchMate_AI
>>>>>>> c18e84a1276c170149bb5a989b8a0aece9857299
