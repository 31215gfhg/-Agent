import os
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
SEMANTIC_SCHOLAR_API_KEY = os.getenv("SEMANTIC_SCHOLAR_API_KEY")
MODEL_NAME = os.getenv("MODEL_NAME", "gpt-4o")
MAX_PAPERS = int(os.getenv("MAX_PAPERS", "10"))
