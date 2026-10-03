from sentence_transformers import SentenceTransformer
import numpy as np

model = SentenceTransformer("all-MiniLM-L6-v2")

texts = [
    "Python is a programming language.",
    "Java is also used to build software.",
    "The weather is sunny today."
]

embeddings = model.encode(texts)

question = "What can I use to develop software?"

question_embedding = model.encode([question])[0]

similarities = []

for i, embedding in enumerate(embeddings):
    similarity = np.dot(question_embedding, embedding) / (
        np.linalg.norm(question_embedding) * np.linalg.norm(embedding)
    )

    similarities.append((texts[i], similarity))

similarities.sort(key=lambda x: x[1], reverse=True)

print("\nQuestion:", question)

print("\nMost relevant results:")

for text, score in similarities:
    print(f"{score:.4f} → {text}")