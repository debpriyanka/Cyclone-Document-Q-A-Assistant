
from pathlib import Path
import json
import re
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer


# --------------------------------------------------
# 1. LOAD DATABASE AND EMBEDDING MODEL
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parents[2]
DATA_DIR = BASE_DIR / "prototype" / "data"

INDEX_FILE = DATA_DIR / "faiss_index.bin"
METADATA_FILE = DATA_DIR / "metadata.json"

with open(METADATA_FILE, "r", encoding="utf-8") as f:
    metadata = json.load(f)

print("Loading embedding model...")

model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)

print("Embedding model loaded successfully!")

index = faiss.read_index(str(INDEX_FILE))


# --------------------------------------------------
# 2. RETRIEVE RELEVANT DOCUMENTS
# --------------------------------------------------

def retrieve_documents(question, top_k=20):

    query_embedding = model.encode(
        [question],
        convert_to_numpy=True
    ).astype("float32")

    faiss.normalize_L2(query_embedding)

    scores, indices = index.search(
        query_embedding,
        top_k
    )

    results = []

    for score, idx in zip(scores[0], indices[0]):

        if idx == -1:
            continue

        results.append({
            "similarity": float(score),
            "source": metadata[idx]["source"],
            "page": metadata[idx]["page"],
            "chunk_id": metadata[idx]["chunk_id"],
            "text": metadata[idx]["text"]
        })

    return results


# --------------------------------------------------
# 3. EXTRACT COMPLETE SENTENCES
# --------------------------------------------------

def extract_sentences(results):

    candidates = []

    for result in results:

        sentences = re.split(
            r'(?<=[.!?])\s+',
            result["text"]
        )

        for sentence in sentences:

            sentence = sentence.strip()

            if not 45 <= len(sentence) <= 350:
                continue

            if sentence[-1] not in ".!?":
                continue

            candidates.append({
                "sentence": sentence,
                "source": result["source"],
                "page": result["page"],
                "similarity": result["similarity"]
            })

    return candidates


# --------------------------------------------------
# 4. RANK SENTENCES BY SEMANTIC SIMILARITY
# --------------------------------------------------

def rank_sentences(question, candidates):

    if not candidates:
        return []

    question_embedding = model.encode(
        [question],
        convert_to_numpy=True
    )

    sentence_texts = [
        item["sentence"] for item in candidates
    ]

    sentence_embeddings = model.encode(
        sentence_texts,
        convert_to_numpy=True
    )

    question_embedding = question_embedding / np.linalg.norm(
        question_embedding,
        axis=1,
        keepdims=True
    )

    sentence_embeddings = sentence_embeddings / np.linalg.norm(
        sentence_embeddings,
        axis=1,
        keepdims=True
    )

    similarities = np.dot(
        sentence_embeddings,
        question_embedding.T
    ).flatten()

    for i, item in enumerate(candidates):

        item["score"] = (
            0.8 * float(similarities[i])
            + 0.2 * item["similarity"]
        )

    return sorted(
        candidates,
        key=lambda x: x["score"],
        reverse=True
    )


# --------------------------------------------------
# 5. GENERATE ANSWER WITH PAGE CITATIONS
# --------------------------------------------------

def generate_answer(question):

    results = retrieve_documents(
        question,
        top_k=20
    )

    if not results or results[0]["similarity"] < 0.40:

        return (
            "I could not find sufficiently relevant "
            "information in the available documents.",
            []
        )

    candidates = extract_sentences(results)

    ranked = rank_sentences(
        question,
        candidates
    )

    if not ranked:

        return (
            "I could not find a suitable answer "
            "in the documents.",
            []
        )

    process_terms = [
        "tangentially",
        "vortex",
        "swirling",
        "centrifugal force",
        "separating",
        "air stream",
        "dust particles",
        "outer wall",
        "periphery",
        "downward",
        "cone",
        "collection chamber",
        "clean air",
        "gravity"
    ]

    heading_terms = [
        "description and functions",
        "working principle",
        "table of contents",
        "applications:",
        "features:"
    ]

    # Calculate an improved score
    for item in ranked:

        sentence = item["sentence"]
        lower_sentence = sentence.lower()

        term_count = sum(
            term in lower_sentence
            for term in process_terms
        )

        item["final_score"] = (
            item["score"] + 0.08 * term_count
        )

    ranked.sort(
        key=lambda x: x["final_score"],
        reverse=True
    )

    # Select relevant, non-duplicate sentences
    selected = []

    for item in ranked:

        sentence = item["sentence"]
        lower_sentence = sentence.lower()

        # Remove headings
        if any(
            term in lower_sentence
            for term in heading_terms
        ):
            continue

        # Remove very short sentences
        if len(sentence.split()) < 8:
            continue

        # Remove duplicate sentences
        if sentence in [
            existing["sentence"]
            for existing in selected
        ]:
            continue

        selected.append(item)

        if len(selected) == 4:
            break

    if not selected:

        return (
            "I could not find a suitable answer "
            "in the documents.",
            []
        )

    # Combine selected sentences
    answer = " ".join(
        item["sentence"]
        for item in selected
    )

    # Generate PDF page citations
    sources = []

    for item in selected:

        citation = (
            f"{item['source']}, Page {item['page']}"
        )

        if citation not in sources:
            sources.append(citation)

    return answer, sources


# --------------------------------------------------
# 6. TERMINAL TESTING
# --------------------------------------------------

if __name__ == "__main__":

    question = input(
        "\nEnter your question: "
    )

    print("\nSearching technical documents...")

    answer, sources = generate_answer(question)

    print("\n" + "=" * 65)
    print("ANSWER")
    print("=" * 65)

    print(answer)

    print("\n" + "=" * 65)
    print("SOURCE CITATIONS")
    print("=" * 65)

    if sources:

        for source in sources:
            print(f"- {source}")

    else:
        print("No relevant sources found.")
