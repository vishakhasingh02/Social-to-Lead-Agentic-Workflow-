import json
import os
from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

with open("knowledge.json", "r") as f:
    KNOWLEDGE_BASE = json.load(f)
