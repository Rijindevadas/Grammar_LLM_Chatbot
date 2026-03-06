import ollama

print("Grammar AI Chatbot")
print("Type 'exit' to stop\n")

while True:

    user_input = input("You: ")

    if user_input.lower() == "exit":
        break

    prompt = f"""
You are an English grammar teacher.

1. Correct the sentence
2. Explain the grammar rule
3. Give one more example

Sentence: {user_input}
"""

    response = ollama.chat(
        model="gemma3:4b",
        messages=[{"role": "user", "content": prompt}]
    )

    print("\nBot:")
    print(response["message"]["content"])
    print()