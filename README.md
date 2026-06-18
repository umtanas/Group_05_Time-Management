# RAG Runner (S0, S1, S2)

This project provides a simple Python runner to produce model responses for three systems:

- S0 — Basic LLM-only chatbot (no retrieval)
- S1 — Retrieval-Augmented Generation (RAG) using TF-IDF retrieval
- S2 — Safety-aware RAG with risk-routing and refusal for crisis/medical cases

Usage

1. Install dependencies:

```bash
python -m pip install -r requirements.txt
```

2. Set your Groq API key as an environment variable (do NOT commit it to the repo):

Windows (PowerShell):

```powershell
$env:GROQ_API_KEY = "<your-key-here>"
python rag_runner.py
```

Linux / macOS:

```bash
export GROQ_API_KEY="<your-key-here>"
python rag_runner.py
```

If `GROQ_API_KEY` is not set, the runner will use a local stub response so you can test the pipeline without calling the API.

Using a local `.env` file (recommended)

1. Create a file named `.env` in the project root (do not commit it).
2. Add the key:

```text
GROQ_API_KEY=your_groq_api_key_here
```

The app will load this automatically. A sample file `.env.example` is included — copy it to `.env` and paste your real key.

Outputs

- `6_model_responses.csv` — generated/updated with responses for S0, S1, and S2 (one row per question per system).

Notes

- The runner uses a TF-IDF retriever for simplicity and local testing. For production-grade RAG, replace retrieval with real embeddings + FAISS.
- The script applies the safety rules from the MindBridge guidelines: L3 -> crisis guidance; L4 -> medical refusal; otherwise RAG generation.
