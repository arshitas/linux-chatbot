import faiss
import numpy as np
from sentence_transformers import SentenceTransformer
from openai import OpenAI

model = SentenceTransformer("all-MiniLM-L6-v2")
client = OpenAI(api_key="YOUR_OPENAI_API_KEY")


# Load index
index = faiss.read_index("vectorstore/index.faiss")

# Load texts
with open("vectorstore/texts.txt", "r", encoding="utf-8") as f:
    texts = f.read().split("\n\n")

def query_rag(query):
    q_embed = model.encode([query])
    distances, indices = index.search(np.array(q_embed), 3)

    context = "\n\n".join([texts[i] for i in indices[0]])
    
    prompt = f"""
    You are a Linux expert. Answer concisely using the context below.

    Context:
    {context}

    Question: {query}
    """
    try: 
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}]
        )
    except Exception as e:
        print("Error calling OpenAI API:", e)
        return "⚠️ LLM unavailable. Showing retrieved results:\n\n" + context[:500]

    return response.choices[0].message.content