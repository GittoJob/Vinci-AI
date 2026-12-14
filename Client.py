import ollama

MODEL = "llama3.2"

print("=== Local AI Chat ===")
print(f"Model: {MODEL}")
print("Type 'exit' to quit.\n")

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
                {"role": "user", "content": prompt}
            ]
        )

        print(f"\nAI: {response.message.content}\n")

    except Exception as e:
        print(f"\nError: {e}\n")
