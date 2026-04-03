import ollama


def get_llm_response(context, question):
    response = ollama.chat(
        model="tinyllama",
        messages=[
            {
                "role": "system",
                "content": "Answer ONLY from the given context. If not found, say 'I don't know'.",
            },
            {"role": "user", "content": f"Context:\n{context}\n\nQuestion: {question}"},
        ],
    )

    return response["message"]["content"]
