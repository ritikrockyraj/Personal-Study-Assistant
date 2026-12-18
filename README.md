# Personal Study Assistant

End-to-end study tool for PDF/TXT files: local document parsing and chunking, MiniLM embeddings, FAISS retrieval, Groq-backed grounded Q&A, map-reduce summaries, MCQ practice with grading, and flashcards in a Streamlit UI. Uploaded files are processed by the app; keep API credentials in environment variables and never commit `.env`.

## Features
- PDF and TXT ingestion with page/source metadata and configurable chunking
- Local `sentence-transformers/all-MiniLM-L6-v2` embeddings + FAISS similarity search
- RAG Q&A with retrieved source chunks shown alongside the answer
- Map-reduce summarization for long documents
- MCQ generation, deterministic answer grading, and navigable flashcards
- Environment-driven configuration and unit tests

## Run locally
Python 3.10+ recommended.

```bash
git clone https://github.com/ritikrockyraj/Personal-Study-Assistant.git
cd Personal-Study-Assistant
python -m venv .venv
# Windows: .venv\\Scripts\\activate
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```
Add your Groq key to `.env` as `GROQ_API_KEY=...`, then run:

```bash
streamlit run app.py
```
Upload a PDF/TXT in the sidebar, click **Load Document**, and choose an action. The MiniLM model downloads on first use. Generated outputs are saved under `outputs/`.

For Streamlit Community Cloud, add `GROQ_API_KEY` in the app's **Settings > Secrets**. Keep the key out of source files and commits.

## Configuration
| Variable | Purpose | Default |
|---|---|---|
| `GROQ_API_KEY` | Groq API key (required) | — |
| `MODEL_NAME` | Groq chat model | `llama-3.1-8b-instant` |
| `TEMPERATURE` | Generation temperature | `0.2` |
| `EMBEDDING_MODEL` | Hugging Face sentence embedding model | `sentence-transformers/all-MiniLM-L6-v2` |
| `CHUNK_SIZE` / `CHUNK_OVERLAP` | Text splitting | `1000` / `150` |
| `TOP_K` | Retrieved chunks for Q&A | `5` |

## Tests
```bash
python -m unittest discover -s tests -v
```

## Architecture
`app.py` (Streamlit) → `StudyAssistant` orchestration → `DocumentLoader` → chunks with page metadata → MiniLM embeddings + FAISS → retrieval and Groq response. Summarization/quiz/flashcard modules use the shared Groq model factory (`src/llm.py`).

## Resume-ready description
**Personal Study Assistant | Python, Streamlit, LangChain, Groq, FAISS, MiniLM**
- Built an end-to-end study assistant that ingests PDF/TXT materials, chunks and embeds content with MiniLM, indexes it in FAISS, and answers questions with retrieved source passages.
- Implemented map-reduce document summaries, source-grounded MCQ generation with scoring, and flashcard creation through a Groq-powered LLM pipeline.
- Delivered a Streamlit interface with environment-based configuration, document statistics, source inspection, and local export workflows; added unit tests for ingestion, grading, and core assistant behavior.

Only add evaluation figures (hit@5, faithfulness, latency, corpus/page counts) after measuring them on a documented test set; do not leave placeholders or claim unmeasured results.

## Security and limitations
Never commit API keys or private study files. RAG answers can be wrong; verify against cited passages. FAISS persistence loading uses Python pickle-backed files—only load indexes you created and trust.
