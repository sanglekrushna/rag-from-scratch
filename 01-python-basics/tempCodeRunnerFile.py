#RAG CONNECTION
chunks = [
    {"id": 1, "text": "RAG is a technique", "source": "doc1.pdf"},
    {"id": 2, "text": "LLM hallucinates", "source": "doc1.pdf"},
    {"id": 3, "text": "Embeddings are Vectors", "source": "doc2.pdf"},
]

#Keyword Search(Retrieval in simple version)
query="llm"
results=[]

for chunk in chunks:
    if query in chunk["text"].lower():
        results.append(chunk)
if not results:
    print("no results found")

else:
    for r in results:
        print(f"Chunk{r['id']}:{r['text']}")

# same thing with comprehension
results=[c for c in chunks if query in c["text"].lower()]