from fastapi import FastAPI
from llm.rag_pipeline import query_rag

app = FastAPI()

@app.get("/ask")
def ask(query: str):
    answer = query_rag(query)
    return {"answer": answer}