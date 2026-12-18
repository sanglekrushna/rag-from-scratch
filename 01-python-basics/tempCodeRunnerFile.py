import json
from pathlib import Path

def load_documents(folder):
    docs = []
    for file in Path(folder).glob("*.txt"):
        docs.append({
            "source": file.name,
            "text": file.read_text(encoding="utf-8")
        })
    return docs

def chunk_text(text, chunk_size=200):
    return [text[i:i + chunk_size] for i in range(0, len(text), chunk_size)]

def build_chunks(docs):
    chunks = []
    for doc in docs:
        for i, piece in enumerate(chunk_text(doc["text"])):
            chunks.append({"source": doc["source"], "chunk_id": i, "text": piece})
    return chunks

docs = load_documents("docs")
chunks = build_chunks(docs)

with open("chunks.json", "w", encoding="utf-8") as f:
    json.dump(chunks, f, indent=2, ensure_ascii=False)