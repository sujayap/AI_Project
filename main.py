import ollama

# Load knowledge base
with open("data.txt", "r", encoding="utf-8") as f:
    knowledge = f.read()

print("✅ Hybrid RAG System Ready!")

while True:
    question = input("\nAsk: ").strip()
    if not question:
        continue

    # Step 1: Strict classifier — only YES/NO
    classifier_prompt = f"""
You are a strict classifier.

If the question is directly related to Sri Sai Ram Engineering College, reply ONLY with YES.
Otherwise reply ONLY with NO.
Do not write anything else, no explanations.

Question: {question}
"""

    classifier_response = ollama.chat(
        model="tinyllama", messages=[{"role": "user", "content": classifier_prompt}]
    )

    decision = classifier_response["message"]["content"].strip().upper().split()[0]
    if decision not in ["YES", "NO"]:
        decision = "NO"

    # Step 2: Build final prompt
    if decision == "YES":
        # Use RAG — factual only, short answers
        final_prompt = f"""
You are a factual assistant.

Answer the question ONLY using the context below.
Do NOT give extra advice, explanations, or next steps.
If the answer is not in the context, reply: "I don't know".

Context:
{knowledge}

Question:
{question}
"""
    else:
        # Use TinyLlama for general question
        final_prompt = f"Answer briefly: {question}"

    # Step 3: Get response
    response = ollama.chat(
        model="tinyllama", messages=[{"role": "user", "content": final_prompt}]
    )

    answer = response["message"]["content"].strip()
    print("\n🤖:", answer)
