
import os
import json
import hashlib

import redis
import faiss
import numpy as np

from dotenv import load_dotenv
from sentence_transformers import SentenceTransformer


# --------------------------------
# 1. LOAD ENVIRONMENT VARIABLES
# --------------------------------

load_dotenv()


# --------------------------------
# 2. CONNECT TO REDIS
# --------------------------------

r = redis.Redis(
    host=os.getenv("REDIS_HOST"),
    port=int(os.getenv("REDIS_PORT")),
    username=os.getenv("REDIS_USERNAME"),
    password=os.getenv("REDIS_PASSWORD"),
    decode_responses=True,
    ssl=os.getenv("REDIS_SSL", "False").lower() == "true"
)

r.ping()
print("Redis connected successfully!")


# --------------------------------
# 3. LOAD EMBEDDING MODEL
# --------------------------------

model = SentenceTransformer("all-MiniLM-L6-v2")

dimension = model.get_embedding_dimension()

print("Embedding model loaded!")


# --------------------------------
# 4. INITIALIZE FAISS CACHE INDEX
# --------------------------------

index = faiss.IndexFlatIP(dimension)

cache_keys = []

SIMILARITY_THRESHOLD = 0.75
TTL = 300


# --------------------------------
# 5. CREATE UNIQUE CACHE KEY
# --------------------------------

def create_cache_key(question):

    normalized = question.strip().lower()

    question_hash = hashlib.sha256(
        normalized.encode()
    ).hexdigest()

    return f"semantic:{question_hash}"


# --------------------------------
# 6. GENERATE QUESTION EMBEDDING
# --------------------------------

def generate_embedding(question):

    embedding = model.encode(
        question,
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    return np.array(
        embedding,
        dtype=np.float32
    ).reshape(1, -1)


# --------------------------------
# 7. REFRESH FAISS CACHE INDEX
# --------------------------------

def refresh_cache_index():

    global index

    # Reset old index to avoid stale or duplicate vectors
    index.reset()
    cache_keys.clear()

    # Load currently valid cache entries from Redis
    for key in r.scan_iter(match="semantic:*"):

        data = r.hgetall(key)

        if not data:
            continue

        if "embedding" not in data or "answer" not in data:
            continue

        try:

            embedding = np.array(
                json.loads(data["embedding"]),
                dtype=np.float32
            ).reshape(1, -1)

            if embedding.shape[1] != dimension:
                continue

            index.add(embedding)
            cache_keys.append(key)

        except (ValueError, TypeError, json.JSONDecodeError):
            continue

    print("Cache index refreshed!")
    print("Total cached vectors:", index.ntotal)


# --------------------------------
# 8. SEARCH SEMANTIC CACHE
# --------------------------------

def search_semantic_cache(question):

    # Refresh index to remove expired Redis entries
    refresh_cache_index()

    query_embedding = generate_embedding(question)

    if index.ntotal == 0:
        return None

    k = min(5, index.ntotal)

    scores, positions = index.search(
        query_embedding,
        k
    )

    for score, position in zip(scores[0], positions[0]):

        if position == -1:
            continue

        if score < SIMILARITY_THRESHOLD:
            continue

        key = cache_keys[position]

        data = r.hgetall(key)

        if data and "answer" in data:

            print("SEMANTIC CACHE HIT!")

            print(
                "Similarity score:",
                round(float(score), 3)
            )

            return data["answer"]

    return None


# --------------------------------
# 9. STORE ANSWER IN REDIS
# --------------------------------

def store_in_cache(question, answer):

    key = create_cache_key(question)

    embedding = generate_embedding(question)

    r.hset(
        key,
        mapping={
            "question": question,
            "answer": answer,
            "embedding": json.dumps(
                embedding.flatten().tolist()
            )
        }
    )

    # Automatically expire this cache entry
    r.expire(key, TTL)

    print("Answer stored in Redis!")

    # Update FAISS index with the new entry
    refresh_cache_index()
