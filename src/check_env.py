"""Check that the Groq key loads from .env, without printing it."""
import os
from dotenv import load_dotenv

load_dotenv()
key = os.getenv("GROQ_API_KEY")
if key:
    print(f"GROQ_API_KEY loaded: {len(key)} characters, starts with {key[:4]}")
else:
    print("GROQ_API_KEY not found")