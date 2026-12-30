
from google import genai
from dotenv import load_dotenv

# Load API key from .env
load_dotenv()

# Connect to Gemini
client = genai.Client()

print("Connected to Gemini!")

# Send a test prompt
response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="Explain RAG in two simple sentences."
)

print("\nGemini Response:")
print(response.text)
