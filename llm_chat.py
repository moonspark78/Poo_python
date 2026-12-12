import os
from openai import OpenAI

# Compatible OpenAI, Groq, Mistral ou Ollama en local
client = OpenAI(
    api_key=os.getenv("LLM_API_KEY", "ollama"),
    base_url=os.getenv("LLM_BASE_URL", "http://localhost:11434/v1"),
)