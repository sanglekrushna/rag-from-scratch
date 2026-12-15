#Conditions (if,elif,else)

age=int(input("Enter your Age:"))
if age>=18:
    print("Adult")

elif age >=13:
    print("Teenager")
else:
    print("Child")

#Logical Operators
age=int(input("Enter Age:"))
has_ID=True

if age >=18 and has_ID:
    print("Entry allowed")

if not has_ID:
    print("We need ID")

#in operator (used in RAG)

text="RAG reduces hallucination"

if "RAG" in text:
    print("Keyword is Present")

if "llm" not in text.lower():
    print("llm is not their")

chunks = []

if not chunks:
    print("Chunk not Found")