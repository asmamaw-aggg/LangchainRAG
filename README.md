# LangchainRAG

A compact retrieval-augmented generation (RAG) project for answering questions about PAN card services for NRIs. It loads a PAN card FAQ dataset, creates a FAISS vector index with Hugging Face embeddings, retrieves relevant context, and generates answers with a small local language model.

## Features

- Parses questions and answers from `dataset.txt`
- Splits document text into overlapping chunks
- Creates semantic embeddings with Hugging Face models
- Stores and searches the index locally with FAISS
- Generates concise answers using `google/flan-t5-small`
- Evaluates answers with ROUGE, WER, cosine similarity, precision, recall, and F1
- Provides an optional Gradio chat interface

## Repository files

- `LangchainRAG.ipynb` — main RAG, evaluation, and Gradio workflow
- `dataset.txt` — PAN card and NRI service knowledge base
- `test_data.csv` — 34 question-and-answer examples
- `faiss_doc_idx/` — prebuilt FAISS index
- `run_safe_parts.py` — lightweight dataset parsing and dependency check
- `requirements.txt` — Python dependencies

## Setup

Python 3.12 is used in the notebook environment.

```bash
pip install -r requirements.txt
```

Launch Jupyter Notebook:

```bash
jupyter notebook LangchainRAG.ipynb
```

You can also run the lightweight check without loading the full RAG models:

```bash
python run_safe_parts.py
```

## Usage

Run the notebook cells in order. The workflow:

1. Loads `dataset.txt`
2. Creates text chunks
3. Builds or loads the FAISS vector store
4. Retrieves relevant document context
5. Sends the context and question to the Flan-T5 model
6. Optionally launches the Gradio chat interface

## Notes

- The first run may download Hugging Face models and require internet access.
- Answer generation can require substantial memory; CPU execution is supported by the notebook’s lightweight model choices.
- The `gradio_app.py` file is currently empty; the working demo code is in `LangchainRAG.ipynb`.
