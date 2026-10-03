import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

# 1. Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# 2. Our example document chunks
texts = [
    "Python is a programming language used to build software.",
    "Java is another programming language used to build applications.",
    "Databases are used to store and retrieve information.",
    "REST APIs allow different software applications to communicate.",
    "The weather is sunny today."
]

# 3. Convert our chunks into embeddings
embeddings = model.encode(texts)

# FAISS expects float32 numbers
embeddings = np.array(embeddings).astype("float32")

# 4. Create the FAISS index
index = faiss.IndexFlatL2(embeddings.shape[1])

# 5. Put our embeddings into FAISS
index.add(embeddings)

print("Number of vectors stored:", index.ntotal)

# 6. Ask a question
question = "How can I build an application?"

# 7. Convert the question into an embedding
question_embedding = model.encode([question])
question_embedding = np.array(question_embedding).astype("float32")

# 8. Search for the 2 closest chunks
distances, results = index.search(question_embedding, 2)

print("\nQuestion:", question)
print("\nMost relevant chunks:")

for i, result_index in enumerate(results[0]):
    print(f"\nResult {i + 1}")
    print("Distance:", distances[0][i])
    print("Text:", texts[result_index])