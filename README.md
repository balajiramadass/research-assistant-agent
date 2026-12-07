# Agentic RAG + Research Assistant

Two AI apps built from scratch (raw Anthropic API, no LangChain) that share
one infrastructure layer, with a UI that shows every step of what happens
inside: chunking, embedding, retrieval and tool calling.

## Demo

**RAG Document Q&A** — upload a PDF/TXT, ask questions, see chunks and similarity scores.
![RAG demo](docs/rag-demo.png)

**Research Assistant** — an agent that searches the web and reads pages using tool calling.
![Research demo](docs/research-demo.png)

## Architecture

```mermaid
flowchart TD
    subgraph shared
        L[logger.py<br/>StepLogger]
        LLM[llm.py<br/>Claude API calls]
        V[vector_store.py<br/>Embeddings + Chroma]
        A[agent_loop.py<br/>Tool-calling loop]
        U[ui.py<br/>Log panel]
    end
    subgraph rag_qa
        I[ingestion.py<br/>extract + chunk]
        R[answer.py<br/>retrieve + answer]
        RA[app.py]
    end
    subgraph research_assistant
        T[tools.py<br/>web_search, fetch_page]
        SA[app.py]
    end
    I --> V
    R --> V
    R --> LLM
    RA --> R
    RA --> U
    T --> A
    A --> LLM
    SA --> A
    SA --> U
    L -.-> I
    L -.-> V
    L -.-> A
```

## How it works

**RAG pipeline:** upload → extract text → split into overlapping chunks →
embed with `all-MiniLM-L6-v2` (384 dimensions) → store in ChromaDB →
embed the question → retrieve top-k by cosine similarity → build a prompt
with only those chunks → Claude answers from the context only.

**Research agent:** question → Claude decides whether to call a tool →
tool runs (DuckDuckGo search or page fetch) → result returned to Claude →
loop until a final answer, with a `MAX_ITERATIONS` guardrail.

## Design decisions

- **Shared `StepLogger`:** every stage writes to one timeline, which the UI renders.
- **Shared infra:** both apps reuse `llm.py`, `agent_loop.py`, `logger.py` and the log panel.
- **Grounded answers:** the RAG system prompt forbids answering outside the context.
- **Native tool calling** instead of regex-parsing text, as in my earlier ReAct agent.

## What I learned

- <Chunk size changes retrieval ranking. Example: in my test the hallucination
  sentence ranked last at chunk size 200 because ...>
- <Streamlit reruns the whole script, so state lives in `st.session_state`>
- <Your own lessons: one or two real bugs you hit and fixed>

## Run it

```bash
git clone https://github.com/balajiramadass/research-assistant-agent.git
cd research-assistant-agent
python -m venv venv
venv\Scripts\activate          # Windows
pip install -r requirements.txt
set ANTHROPIC_API_KEY=your-key  # PowerShell: $env:ANTHROPIC_API_KEY="your-key"

python -m streamlit run rag_qa/app.py
python -m streamlit run research_assistant/app.py
```

## Limitations and next steps

- Fixed-size chunking can cut words in half; next: sentence/paragraph-aware splitting
- No OCR for scanned PDFs
- Single-document RAG; next: multi-document with source filtering
- Next project: rebuild the research agent in LangGraph and compare