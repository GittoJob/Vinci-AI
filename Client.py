import ollama

MODEL = "qwen2.5:3b"

print("=== Local AI Chat ===")
print(f"Model: {MODEL}")
print("Type 'exit' to quit.\n")

tools = []

while True:
    prompt = input("You: ")

    if prompt.lower() in ["exit", "quit"]:
        break

    if not prompt.strip():
        continue

    try:
        response = ollama.chat(
            model=MODEL,
            messages=[
                {"role": "user", "content": prompt},
                {"role": "assistant", "content": ""} #Chat Geschiedenis Voor toekomstig Chat Contex Functies
            ]
        )

        print(f"\nAI: {response.message.content}\n")

    except Exception as e:
        print(f"\nError: {e}\n")
