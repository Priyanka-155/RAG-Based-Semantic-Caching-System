
import json
import numpy as np

from pathlib import Path
from sentence_transformers import SentenceTransformer
from chunking import split_into_chunks
from pdf_loader import extract_text_from_pdf, PDF_PATH


# Project directories
BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"

# Load our embedding model
print("Loading embedding model...")

model = SentenceTransformer("all-MiniLM-L6-v2")

print("Embedding model loaded!")


if __name__ == "__main__":

    # Step 1: Extract PDF text
    print("\nExtracting PDF text...")

    text = extract_text_from_pdf(PDF_PATH)

    # Step 2: Create chunks
    print("\nCreating chunks...")

    chunks = split_into_chunks(text)

    print("Total chunks:", len(chunks))

    # Step 3: Generate embeddings
    print("\nGenerating embeddings...")

    embeddings = model.encode(
        chunks,
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    # Step 4: Save embeddings
    np.save(DATA_DIR / "chunk_embeddings.npy", embeddings)

    # Save original chunks
    with open(DATA_DIR / "chunks.json", "w", encoding="utf-8") as file:
        json.dump(chunks, file, ensure_ascii=False, indent=4)

    # Step 5: Display results
    print("\nEmbedding generation completed!")

    print("Embedding shape:", embeddings.shape)

    print("Number of chunks:", len(chunks))

    print("Dimensions per embedding:", embeddings.shape[1])

    print("\nFirst embedding:")
    print(embeddings[0])
