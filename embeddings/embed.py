import numpy as np
from sentence_transformers import SentenceTransformer
import faiss

model = SentenceTransformer("all-MiniLM-L6-v2")

# Load chunks
with open("data/processed/chunks.txt", "r", encoding="utf-8") as f:
    texts = f.read().split("\n\n")

embeddings = model.encode(texts)

# Save FAISS index
dim = embeddings.shape[1]
index = faiss.IndexFlatL2(dim)
index.add(np.array(embeddings))

faiss.write_index(index, "vectorstore/index.faiss")

# Save texts mapping
with open("vectorstore/texts.txt", "w", encoding="utf-8") as f:
    for t in texts:
        f.write(t + "\n\n")

print("Embeddings + index created")