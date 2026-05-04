def retrieve(query_embedding, index, k=5):
    distances, indices = index.search(query_embedding, k)
    return indices