# Praxa

**Praxa** is a retrieval-augmented generation (RAG) assistant that answers questions about theatre — Broadway and the West End — using up-to-date source documents, not just what a language model memorised during training. Every answer comes back with the pages it was drawn from.

> *"What is Ryan Calais Cameron's most recent play?"*
> Praxa finds the relevant passages in its theatre documents, hands them to the LLM as context, and returns the answer along with the source PDF and page numbers.

## How it works

```
 PDFs ──► load ──► chunk ──► embed ──► Chroma vector store
                                              │
 question ──────────────────────► retrieve top chunks
                                              │
                         prompt (question + context) ──► LLM ──► answer + sources
```

1. **Ingest** (`context.py`): downloads theatre PDFs, splits them into overlapping 1,000-character chunks, embeds each chunk with `sentence-transformers/all-MiniLM-L6-v2` and stores them in a persistent **Chroma** vector database.
2. **Retrieve and generate** (`praxa_rag.py`): a **LangChain** pipeline retrieves the chunks most relevant to the question, inserts them into the prompt, calls the LLM and returns the answer together with the source file and page of each chunk.
3. **Model** (`model.py`): a thin wrapper that sends requests to any model available on **OpenRouter** through its OpenAI-compatible API. The default is `google/gemma-4-31b-it:free`, and you can switch models with one argument.
4. **Interface** (`praxa_client.py`): a **Streamlit** chat UI. *In progress: it currently echoes your messages and is not yet connected to the RAG pipeline.*

## Tech stack

Python · LangChain · Chroma · Hugging Face sentence-transformers · OpenRouter (OpenAI-compatible API) · Streamlit · PyPDF

## Getting started

**Prerequisites:** Python 3.10+ and an [OpenRouter API key](https://openrouter.ai/keys).

```bash
git clone https://github.com/kevinshermansgi-blip/Praxa.git
cd Praxa
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt

export OPENROUTER_API_KEY="your-key-here"
```

**1. Build the vector store.** This downloads the source PDFs and creates `./chromadb`. You only need to do it once.

```bash
python context.py
```

**2. Ask a question from Python:**

```python
from praxa_rag import answer_and_sources

result = answer_and_sources("What Broadway shows have had more than 10,000 performances?")
print(result["answer"])
print(result["sources"])
```

Or run `python praxa_rag.py` to see a demonstration of each pipeline stage.

**3. Launch the chat UI (in progress):**

```bash
streamlit run praxa_client.py
```

## Project structure

| File | Purpose |
|---|---|
| `context.py` | Download, load, chunk and embed PDFs; create or open the Chroma store |
| `model.py` | OpenRouter chat-model wrapper |
| `praxa_rag.py` | Retrieval and generation chain; `answer_and_sources()` |
| `praxa_client.py` | Streamlit chat front end |
| `docs/` | Source PDFs on current Broadway and West End shows |

## Roadmap

- Connect the Streamlit UI to `answer_and_sources()` and show citations in the chat
- Add more source documents and a command to refresh the vector store
- Evaluate answer quality across different OpenRouter models

## Acknowledgements

Built as part of a [Quantic School of Business and Technology](https://quantic.edu) course project. The starter code was provided by Quantic.
