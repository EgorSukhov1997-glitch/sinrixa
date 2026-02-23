import ollama

def generate_answer(text):
    response = ollama.chat(
        model="llama3",
        messages=[{"role": "user", "content": text}]
    )

    return response["message"]["content"]
