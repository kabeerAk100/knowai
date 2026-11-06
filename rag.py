
import os
import numpy as np
import faiss

from pypdf import PdfReader
from sentence_transformers import SentenceTransformer
from openai import OpenAI
from dotenv import load_dotenv

# 1. Load API key from .env
load_dotenv()

client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

# 2. Load the PDF
reader = PdfReader("data/python_notes.pdf")

text = ""

for page in reader.pages:
    text += page.extract_text() or ""

print("PDF loaded!")

# 3. Split the PDF text into small chunks
chunk_size = 500

chunks = [
    text[i:i + chunk_size]
    for i in range(0, len(text), chunk_size)
]

print("Total chunks:", len(chunks))

# 4. Convert chunks into embeddings
model = SentenceTransformer("all-MiniLM-L6-v2")

embeddings = model.encode(chunks)

embeddings = np.array(embeddings).astype("float32")

print("Embeddings created!")

# 5. Store embeddings in FAISS
index = faiss.IndexFlatL2(embeddings.shape[1])

index.add(embeddings)

print("FAISS index ready!")


# 6. Keep asking questions
chat_history = []
while True:

    question = input("\nAsk a question about your PDF (or type 'exit'): ")

    # Stop when the user types exit
    if question.lower() == "exit":
        print("Goodbye!")
        break

    # 7. Convert the question into an embedding
    question_embedding = model.encode([question])

    question_embedding = np.array(
        question_embedding
    ).astype("float32")

    # 8. Find the 3 most relevant chunks
    distances, results = index.search(
        question_embedding, 3
    )

    context = ""
    sources = []

    for result_index in results[0]:
        if result_index != -1:
            context += chunks[result_index] + "\n"
            sources.append(result_index)

    # 9. Send the question and context to Groq
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "system",
                "content": (
                    "Answer using the provided PDF context. "
                    "If the answer is not in the context, "
                    "say you could not find it in the PDF."
                )
            },
            *chat_history,
            {
                "role": "user",
                "content": f"""
        PDF context:
        {context}

        Question:
        {question}
        """
            }
        ]
    )

    # 10. Display the final answer
    answer = response.choices[0].message.content

    print("\nAI Answer:")
    print(answer)

    print("\nSources used:")

    for source in sources:
        print(f"- PDF chunk {source}")

    # 11. Save the user's question
    chat_history.append({
        "role": "user",
        "content": question
    })

    # 12. Save the AI's answer
    chat_history.append({
        "role": "assistant",
        "content": answer
    })
