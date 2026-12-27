# Technical Notes – Cyclone Document Q&A Assistant

## 1. Introduction

The Cyclone Document Q&A Assistant is a Retrieval-Augmented Generation (RAG)-based prototype designed to retrieve technical information from a collection of cyclone separator PDF documents.

The system accepts natural-language questions, searches relevant document passages and returns selected sentences with source filenames and page numbers.

The current implementation uses extractive answer selection rather than an external generative LLM.

## 2. Dataset and Document Processing

The document collection contains 11 technical PDF files related to:

- Cyclone separator working principles
- Dust collection and separation
- Equipment operation
- Maintenance procedures
- Emission control
- Industrial cyclone systems

### Text extraction

PyPDF is used to extract text from each PDF page.

The extraction process preserves:
- Source PDF filename
- Page number
- Extracted page text

The extracted page-level information is stored in `pages.json`.

## 3. Text Chunking Strategy

Long documents are divided into smaller text segments called chunks.

The implementation uses the following configuration:

| Parameter | Value |
|---|---:|
| Chunk size | 800 characters |
| Chunk overlap | 150 characters |
| Chunking unit | Individual PDF pages |

### Why chunking is required

- Large documents are easier to search when divided into smaller sections.
- Smaller chunks provide more focused retrieval results.
- Overlap helps preserve information across chunk boundaries.
- Page-level chunking allows citations to identify the original PDF page.

### Result

The system processed 194 pages containing text and generated 492 chunks.

The chunks are stored in `chunks.json`.

## 4. Embedding Model

The system uses the Hugging Face Sentence Transformers model:

`sentence-transformers/all-MiniLM-L6-v2`

### Purpose

An embedding model converts text into numerical vectors that represent semantic meaning.

The same model converts:
- Document chunks into vectors during indexing.
- User questions into vectors during retrieval.

The embedding dimension is 384.

### Why this model?

- Open-source and freely available.
- Suitable for semantic similarity search.
- Relatively lightweight.
- Practical for a CPU-based prototype.

## 5. Vector Database and Similarity Search

FAISS (Facebook AI Similarity Search) is used to store and search document embeddings.

The implementation uses:

`IndexFlatIP`

The embeddings are normalized before indexing. Therefore, the inner product search behaves as cosine similarity search.

### Retrieval workflow

1. Convert the user question into an embedding.
2. Normalize the question embedding.
3. Search the FAISS index.
4. Retrieve the top 20 relevant chunks.
5. Associate each result with its original source and page metadata.

The FAISS index is saved as `faiss_index.bin`, while document metadata is stored separately in `metadata.json`.

## 6. Answer Selection Strategy

The prototype uses extractive answer selection.

The process is:

1. Retrieve the most relevant document chunks.
2. Split retrieved text into complete sentences.
3. Calculate semantic similarity between the question and each sentence.
4. Combine sentence similarity with the original retrieval score.
5. Apply a small relevance adjustment for domain-specific terms.
6. Remove duplicate sentences and unsuitable headings.
7. Select up to four relevant sentences.
8. Display the selected sentences as the answer.

The system also displays the source PDF filename and page number for each selected passage.

This approach keeps answers grounded in the retrieved documents. However, it may produce less fluent answers than a generative language model.

## 7. Guardrails and Hallucination Reduction

The following safeguards are included in the prototype.

### A. Relevance threshold

The system checks the highest retrieval similarity score.

If the score is below 0.40, it returns:

"I could not find sufficiently relevant information in the available documents."

### B. Context-grounded answers

Answers are selected from retrieved document sentences instead of being freely generated.

### C. Source citations

Every selected sentence retains its source filename and page number.

### D. Duplicate removal

Repeated sentences are removed before constructing the final answer.

### E. Limitations of the guardrails

A similarity threshold does not guarantee factual correctness. Semantic retrieval can return related but incomplete passages. Therefore, users should verify important information against the cited source pages.

The current prototype does not implement a dedicated sensitive-query classifier or advanced prompt-injection detector. These should be added before deployment in a production environment.

## 8. Scalability Plan

The current implementation is suitable for a small document collection and a local demonstration.

For approximately 10 times more documents and 100 or more concurrent users, the following improvements are proposed.

### A. Document storage

- Store original PDFs in cloud object storage.
- Maintain document metadata in a persistent database.
- Process newly uploaded documents asynchronously.

### B. Vector search

- Replace the flat FAISS index with an approximate nearest-neighbour index such as IVF or HNSW when the collection becomes large.
- Evaluate a production vector database such as Qdrant or Milvus.
- Use batch embedding generation during document ingestion.

### C. Backend architecture

- Separate the user interface from the retrieval backend.
- Expose retrieval and question-answering functionality through FastAPI.
- Use asynchronous request handling.
- Deploy multiple application workers behind a load balancer.

### D. Performance optimization

- Cache frequently asked questions and their results.
- Reuse the loaded embedding model.
- Batch document embedding operations.
- Monitor query latency, memory use and retrieval quality.

### E. Concurrent users

- Deploy multiple backend instances.
- Use a load balancer to distribute incoming requests.
- Use persistent shared storage for indexes and metadata.
- Apply request limits and queue long-running ingestion tasks.

### F. Monitoring and reliability

Monitor:
- Number of user queries
- Average response time
- Retrieval similarity scores
- Failed requests
- Abstention rate
- Application resource usage

These improvements would help the system handle a larger document collection and a higher number of simultaneous users.

## 9. Testing Strategy

The following tests should be performed:

| Test | Expected result |
|---|---|
| Relevant technical question | Relevant answer with citations |
| Question about cyclone working principle | Relevant passages retrieved |
| Unrelated question | Abstention message |
| Missing or empty question | User receives a validation warning |
| Citation verification | Correct source filename and page number |

## 10. Current Limitations

1. The prototype uses extractive sentence selection instead of generative answer synthesis.
2. PDF image-only pages may not produce extractable text without OCR.
3. Retrieval quality depends on the embedding model and document quality.
4. The FAISS flat index may become slower as the collection grows.
5. The local Streamlit application is not configured for production-scale concurrent access.
6. The similarity threshold is a heuristic and requires further evaluation.

## 11. Conclusion

The prototype demonstrates a complete basic RAG retrieval workflow, including PDF extraction, page-aware chunking, embedding generation, FAISS indexing, semantic retrieval, extractive answer selection and page-level citations.

The proposed scalability architecture provides a path toward supporting larger document collections and more concurrent users.