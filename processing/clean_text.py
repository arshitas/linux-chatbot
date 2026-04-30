from langchain_text_splitters import RecursiveCharacterTextSplitter
import os

def chunk_text(text):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )
    return splitter.split_text(text)

input_dir = "data/raw_html"
output_file = "data/processed/chunks.txt"

all_chunks = []

for file in os.listdir(input_dir):
    with open(f"{input_dir}/{file}", "r",encoding="utf-8") as f:
        text = f.read()
        chunks = chunk_text(text)
        all_chunks.extend(chunks)

with open(output_file, "w",encoding="utf-8") as f:
    for chunk in all_chunks:
        f.write(chunk + "\n\n")