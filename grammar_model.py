import ollama

def check_grammar(sentence):

    prompt = f"""
You are an English grammar teacher.

1. Correct the sentence
2. Explain the grammar rule
3. Give one more example

Sentence: {sentence}
"""

    response = ollama.chat(
        model="gemma3:4b",
        messages=[{"role": "user", "content": prompt}]
    )

    return response["message"]["content"]