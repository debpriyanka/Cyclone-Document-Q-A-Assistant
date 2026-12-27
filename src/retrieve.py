
from pathlib import Path
import json
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

BASE_DIR = Path(__file__).resolve().parents[2]
DATA_DIR = BASE_DIR / "prototype" / "data"

INDEX_FILE = DATA_DIR / "faiss_index.bin"
METADATA_FILE = DATA_DIR / "metadata.json"

# Load the saved FAISS index
index = faiss.read_index(str(INDEX_FILE))

# Load chunk information
with open(METADATA_FILE, "r", encoding="utf-8") as f:
    metadata = json.load(f)

# Load the same embedding model
print("Loading embedding model...")
model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
print("Model loaded successfully!")


def retrieve_documents(query, top_k=5):

    # Convert the user's question into an embedding
    query_embedding = model.encode(
        [query],
        convert_to_numpy=True
    ).astype("float32")

    # Normalize the query embedding
    faiss.normalize_L2(query_embedding)

    # Search for the most relevant chunks
    scores, indices = index.search(query_embedding, top_k)

    results = []

    for score, idx in zip(scores[0], indices[0]):
        if idx == -1:
            continue

        results.append({
            "similarity": float(score),
            "source": metadata[idx]["source"],
            "chunk_id": metadata[idx]["chunk_id"],
            "text": metadata[idx]["text"]
        })

    return results


if __name__ == "__main__":

    question = input("\nEnter your question: ")

    results = retrieve_documents(question)

    print("\nMost relevant passages:\n")

    for i, result in enumerate(results, start=1):
        print(f"\nResult {i}")
        print(f"Similarity: {result['similarity']:.4f}")
        print(f"Source: {result['source']}")
        print(f"Chunk ID: {result['chunk_id']}")
        print(f"Text:\n{result['text']}")
        print("-" * 80)
