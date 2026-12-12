import os
from openai import OpenAI

# Compatible OpenAI, Groq, Mistral ou Ollama en local
client = OpenAI(
    api_key=os.getenv("LLM_API_KEY", "ollama"),
    base_url=os.getenv("LLM_BASE_URL", "http://localhost:11434/v1"),
)
MODEL = os.getenv("LLM_MODEL", "llama3.2")

messages = [
    {"role": "system", "content": "Tu es un assistant concis, clair et utile."}
]
print(f"=== Chat LLM ({MODEL}) | Tape 'quitter' pour sortir ===\n")
while True:
    user_input = input("Toi : ").strip()
    if not user_input:
        continue
    if user_input.lower() in {"quitter", "exit", "quit"}:
        print("Fin de la session.")
        break
    messages.append({"role": "user", "content": user_input})

    try:
        response = client.chat.completions.create(
            model=MODEL,
            messages=messages,
            temperature=0.7,
        )
        reply = response.choices[0].message.content
        messages.append({"role": "assistant", "content": reply})
        messages = [messages[0]] + messages[-10:]
        tokens = response.usage.total_tokens if response.usage else "?"
        print(f"\nLLM ({tokens} tokens) : {reply}\n")
    except Exception as e:
        print(f"\nErreur : {e}\n")
        messages.pop()