
import redis
import os
import time
import hashlib
from dotenv import load_dotenv

# Load Redis credentials
load_dotenv()

# Connect to Redis
r = redis.Redis(
    host=os.getenv("REDIS_HOST"),
    port=int(os.getenv("REDIS_PORT")),
    username=os.getenv("REDIS_USERNAME"),
    password=os.getenv("REDIS_PASSWORD"),
    decode_responses=True,
    ssl=os.getenv("REDIS_SSL", "False").lower() == "true"
)

# Function to generate a cache key
def create_cache_key(question):
    normalized = question.strip().lower()
    question_hash = hashlib.sha256(
        normalized.encode()
    ).hexdigest()

    return f"rag:answer:{question_hash}"


# Simulate generating an answer
def generate_answer(question):
    print("Generating answer...")

    time.sleep(2)  # Simulate processing time

    return (
        "Machine Learning is a branch of AI "
        "that enables computers to learn patterns "
        "from data and make predictions."
    )


# Main caching function
def get_answer(question):

    cache_key = create_cache_key(question)

    # Check Redis cache
    cached_answer = r.get(cache_key)

    if cached_answer is not None:
        print("CACHE HIT")
        return cached_answer

    else:
        print("CACHE MISS")

        # Generate a new answer
        answer = generate_answer(question)

        # Store answer for 5 minutes
        r.set(cache_key, answer, ex=300)

        print("Answer stored in Redis.")

        return answer


# Test caching
if __name__ == "__main__":

    question = "What is Machine Learning?"

    print("\n--- FIRST REQUEST ---")

    start = time.perf_counter()
    answer1 = get_answer(question)
    time1 = time.perf_counter() - start

    print("Answer:", answer1)
    print("Time:", round(time1, 3), "seconds")

    print("\n--- SECOND REQUEST ---")

    start = time.perf_counter()
    answer2 = get_answer(question)
    time2 = time.perf_counter() - start

    print("Answer:", answer2)
    print("Time:", round(time2, 3), "seconds")

    print("\n--- PERFORMANCE COMPARISON ---")
    print("First request:", round(time1, 3), "seconds")
    print("Second request:", round(time2, 3), "seconds")
