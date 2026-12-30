
import os
import redis
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Connect to Redis Cloud
r = redis.Redis(
    host=os.getenv("REDIS_HOST"),
    port=int(os.getenv("REDIS_PORT")),
    username=os.getenv("REDIS_USERNAME"),
    password=os.getenv("REDIS_PASSWORD"),
    decode_responses=True,
    ssl=os.getenv("REDIS_SSL", "True").lower() == "true"
)

# Test connection
try:
    print("Redis connection:", r.ping())
    print("Connected successfully!")

except redis.exceptions.RedisError as e:
    print("Connection failed:", e)
