import ollama
import Tools.Web

MODEL = ollama.list().models[0].model

available_functions = {
    "Search": Tools.Web.Search
}

tools = [Tools.Web.Search]

print("=== Local AI Chat ===")
print(f"Model: {MODEL}")
print("Type '/help' to To list commands.")

def Input(prompt):
    try:
        stream = ollama.chat(
            model=MODEL,
            messages=[{"role": "user", "content": prompt}],
            stream=True,
        )

        print(f"{MODEL}: ", end="", flush=True)
        for chunk in stream:
            print(chunk.message.content, end="", flush=True)
        print()

    except Exception as e:
        print(f"\nError: {e}")



def Command(prompt):

    args = prompt.split()
    command = args[0].lower()

    if command == "/help":
        print("Commands: /help, /select, /list, /exit")

    elif command == "/select":
        global MODEL
        MODEL = input("Select a model: ")
        print("Model Changed")

    elif command == "/list":
        models = ollama.list()

        for model in models.models:
            print(model.model)

    else:
        print("Unknown command")


while True:
    prompt = input("\nYou: ")
    print("")

    if prompt.lower() in ["/exit", "/quit"]:
        break
        
    if not prompt.strip():
        continue

    if prompt.startswith("/"):
        Command(prompt)
        continue

    Input(prompt)
