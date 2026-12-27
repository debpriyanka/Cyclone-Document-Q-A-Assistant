# Cyclone Document Q&A Assistant

## 1. Project Overview

The Cyclone Document Q&A Assistant is a Retrieval-Augmented Generation (RAG)-based application that helps users find information from technical documents about cyclone separators.

Users can ask questions about cyclone separator working principles, dust separation, operation, maintenance and emission control. The system searches the available PDF documents and returns relevant answers with source filenames and page-number citations.

This prototype uses semantic search and extractive answer selection. It does not use a generative LLM to compose answers.

## 2. Objectives

- Extract text from multiple technical PDF documents.
- Divide extracted text into smaller chunks while preserving page information.
- Convert text chunks into numerical embeddings.
- Store and search embeddings using FAISS.
- Retrieve relevant passages for user questions.
- Display answers with source PDF filenames and page numbers.
- Provide a simple interactive interface using Streamlit.

## 3. Technology Stack

| Component | Technology |
|---|---|
| Programming language | Python |
| PDF extraction | PyPDF |
| Text embeddings | Sentence Transformers |
| Embedding model | all-MiniLM-L6-v2 |
| Vector database | FAISS |
| Numerical processing | NumPy |
| User interface | Streamlit |

## 4. System Workflow

1. Load technical PDF documents.
2. Extract text page by page.
3. Divide page text into overlapping chunks.
4. Generate embeddings using Sentence Transformers.
5. Store embeddings in a FAISS vector index.
6. Accept a natural-language question.
7. Convert the question into an embedding.
8. Retrieve the most relevant document chunks.
9. Rank relevant sentences and select answer passages.
10. Display the answer with PDF filename and page-number citations.

## 5. Project Structure

```text
task2/
│
├── documents/
│   └── Technical PDF documents
│
├── prototype/
│   ├── app.py
│   │
│   ├── src/
│   │   ├── extract_text.py
│   │   ├── chunk_documents.py
│   │   ├── create_vector_db.py
│   │   ├── retrieve.py
│   │   └── answer_question.py
│   │
│   ├── data/
│   │   ├── pages.json
│   │   ├── chunks.json
│   │   ├── metadata.json
│   │   └── faiss_index.bin
│   │
│   └── tests/
│
├── architecture/
├── outputs/
├── README.md
├── notes.md
└── requirements.txt
```

## 6. Installation

Create and activate a Python virtual environment:

```bash
python -m venv venv
```

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Install the required packages:

```bash
pip install -r requirements.txt
```

## 7. Running the Project

Run the following commands from the main project folder.

### Step 1: Extract PDF text

```bash
python prototype/src/extract_text.py
```

### Step 2: Create text chunks

```bash
python prototype/src/chunk_documents.py
```

### Step 3: Build the FAISS vector database

```bash
python prototype/src/create_vector_db.py
```

### Step 4: Run the terminal question-answering system

```bash
python prototype/src/answer_question.py
```

### Step 5: Launch the Streamlit application

```bash
streamlit run prototype/app.py
```

Open the local URL displayed in the terminal to use the application.

## 8. Example Question

**Question:** How does centrifugal force separate dust particles inside a cyclone separator?

The application retrieves relevant passages from the technical PDFs and displays an answer along with source citations, including the document filename and page number.

## 9. Guardrails and Limitations

- The system checks retrieval similarity before returning an answer.
- If relevant information is not found, it returns an abstention message.
- Answers are selected from retrieved document sentences rather than freely generated.
- Source filenames and page numbers are displayed to support verification.
- Answer quality depends on PDF text extraction and retrieval relevance.
- The current prototype does not include an LLM-based response generator or advanced reranking model.

## 10. Future Improvements

- Add a generative language model for more fluent answers.
- Improve retrieval with a reranking model.
- Add support for more document formats.
- Introduce user authentication and access control.
- Deploy the application using a scalable cloud infrastructure.
- Add monitoring, caching and concurrent request handling.

## 11. Conclusion

The project demonstrates a working document question-answering system using semantic retrieval, sentence-transformer embeddings and FAISS. It provides relevant information from technical documents with page-level source citations through a Streamlit interface.