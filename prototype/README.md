# Cyclone Document Q&A Assistant – Prototype

## Overview

This prototype is a local Retrieval-Augmented Generation (RAG) application that answers questions using technical PDF documents related to cyclone separators.

It retrieves relevant passages using semantic similarity and displays answers with source filenames and page numbers.

## Technology Stack

- Python
- Streamlit
- PyPDF
- Sentence Transformers
- FAISS
- NumPy

## Folder Structure

```text
prototype/
│
├── app.py
├── src/
│   ├── extract_text.py
│   ├── chunk_documents.py
│   ├── create_vector_db.py
│   ├── retrieve.py
│   └── answer_question.py
│
├── tests/
│   └── test_rag.py
│
└── data/
    ├── pages.json
    ├── chunks.json
    ├── metadata.json
    ├── faiss_index.bin
    └── extracted/
```

## Installation

Open a terminal in the main project folder and activate the virtual environment:

```powershell
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
pip install -r requirements.txt
```

## Running the Application

Run the following command from the main project folder:

```powershell
streamlit run prototype/app.py
```

The application opens in a browser.

Enter a question related to cyclone separators and click **Get Answer**.

The application displays:
- Answer extracted from relevant technical passages.
- Source PDF filenames.
- Page numbers of the retrieved information.

## Rebuilding the Document Index

If the source documents are changed or new PDFs are added, run the processing scripts from the main project folder:

```powershell
python prototype/src/extract_text.py
python prototype/src/chunk_documents.py
python prototype/src/create_vector_db.py
```

## Running Tests

Run the automated tests from the main project folder:

```powershell
python -m unittest discover -s prototype/tests -p "test_*.py" -v
```

## Important Notes

- The prototype uses extractive sentence selection, not LLM-generated answers.
- The application uses a FAISS vector index for semantic retrieval.
- Source citations identify the PDF filename and page number.
- The first model load may require an internet connection to download the embedding model.
- The prototype is designed for local demonstration and is not configured for production-scale deployment.