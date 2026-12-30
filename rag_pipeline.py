import time
from google import genai
from dotenv import load_dotenv

from faiss_store import search_documents
from semantic_cache import search_semantic_cache, store_in_cache


# --------------------------------
# 1. LOAD ENVIRONMENT VARIABLES
# --------------------------------

load_dotenv()

client = genai.Client()


# --------------------------------
# 2. GENERATE ANSWER USING RAG
# --------------------------------

def generate_answer(question):

    # STEP 1: Check semantic cache first
    cached_answer = search_semantic_cache(question)

    if cached_answer is not None:

        print("\nReturning answer from Redis cache!")

        return cached_answer

    # STEP 2: Cache miss - retrieve documents
    print("\nSEMANTIC CACHE MISS!")
    print("Retrieving relevant documents...")

    retrieved_chunks = search_documents(question, top_k=3)

    if not retrieved_chunks:
        return "No relevant information found in the PDF."

    # STEP 3: Prepare context
    context = "\n\n".join(retrieved_chunks)

    prompt = f"""
    You are a helpful assistant.

    Answer the user's question using only the provided context.

    If the answer is not available in the context,
    clearly say that the information is not available in the PDF.

    Context:
    {context}

    User Question:
    {question}

    Answer:
    """

    # STEP 4: Generate answer using Gemini
    print("\nGenerating answer using Gemini...")

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    answer = response.text

    # STEP 5: Store answer in Redis
    store_in_cache(question, answer)

    return answer


# --------------------------------
# 3. MAIN PROGRAM
# --------------------------------

# --------------------------------
# 3. MAIN PROGRAM
# --------------------------------

if __name__ == "__main__":

    print("\n===== RAG WITH SEMANTIC CACHING =====")

    while True:

        question = input("\nAsk a question (type exit to stop): ")

        if question.strip().lower() == "exit":
            break

        # Start measuring time
        start_time = time.perf_counter()

        answer = generate_answer(question)

        # Stop measuring time
        end_time = time.perf_counter()

        response_time = end_time - start_time

        print("\n===== FINAL ANSWER =====")
        print(answer)

        print("\n===== PERFORMANCE =====")
        print("Response Time:", round(response_time, 4), "seconds")
