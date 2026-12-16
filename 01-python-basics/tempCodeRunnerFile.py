def chunk_text(text,chunk_size=30):
    return[text[i:i + chunk_size]for i in range(0,len(text),chunk_size)]

def search(chunks,query):
    return[c for c in chunks if query.lower() in c.lower()]

def build_prompt(context_chunks,question):
    context="\n".join(context_chunks)
    return f"Context:\n{context}\n\nQuestion: {question}\nAnswer:"

document="RAG is a Technique,LLM hallucinates,RAG reduces it"
chunks=chunk_text(document)
found=search(chunks,"rag")
prompt=build_prompt(found,"What is RAG?")
print(prompt)