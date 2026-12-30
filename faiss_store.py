
import faiss
import numpy as np
import json

from pathlib import Path
from sentence_transformers import SentenceTransformer


# Step 1: Define project paths
BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"


# Step 2: Load saved embeddings and chunks
embeddings = np.load(DATA_DIR / "chunk_embeddings.npy")

with open(DATA_DIR / "chunks.json", "r", encoding="utf-8") as file:
    chunks = json.load(file)


# Step 3: Load embedding model
print("Loading embedding model...")

model = SentenceTransformer("all-MiniLM-L6-v2")

print("Embedding model loaded!")


# Step 4: Load existing FAISS index
index_path = DATA_DIR / "sorting.index"

index = faiss.read_index(str(index_path))

print("\nFAISS index loaded successfully!")
print("Total vectors stored:", index.ntotal)


# Step 5: Search relevant documents
def search_documents(question, top_k=3):

    query_embedding = model.encode(
        [question],
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    query_embedding = query_embedding.astype(np.float32)

    scores, positions = index.search(query_embedding, top_k)

    retrieved_chunks = []

    print("\nUser Question:", question)
    print("\nRelevant Results:")

    for score, position in zip(scores[0], positions[0]):

        if position == -1:
            continue

        chunk = chunks[position]

        retrieved_chunks.append(chunk)

        print("\nSimilarity Score:", round(float(score), 3))
        print("Retrieved Chunk:")
        print(chunk)

    return retrieved_chunks


# Step 6: Test retrieval independently
if __name__ == "__main__":

    test_questions = [
        "Which sorting algorithm uses divide and conquer?",
        "What is the time complexity of Bubble Sort?",
        "How does Quick Sort work?",
        "Which sorting algorithms are non-comparison based?",
        "What is the difference between Merge Sort and Quick Sort?"
    ]

    for question in test_questions:

        search_documents(question, top_k=3)

        print("\n" + "=" * 80)
