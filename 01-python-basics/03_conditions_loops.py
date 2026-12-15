#Conditions (if,elif,else)

# age=int(input("Enter your Age:"))
# if age>=18:
#     print("Adult")

# elif age >=13:
#     print("Teenager")
# else:
#     print("Child")

# #Logical Operators
# age=int(input("Enter Age:"))
# has_ID=True

# if age >=18 and has_ID:
#     print("Entry allowed")

# if not has_ID:
#     print("We need ID")

# #in operator (used in RAG)

# text="RAG reduces hallucination"

# if "RAG" in text:
#     print("Keyword is Present")

# if "llm" not in text.lower():
#     print("llm is not their")

# chunks = [] #empty things are considered as False

# if not chunks:
#     print("Chunk not Found")

# range
for i in range(5):      #0,1,2,3,4
    print(i) 
for i in range(1,6):    #1,2,3,4,5
    print(i)
for i in range(0,20,5): #0,5,10,15 (step 5,5 ka gap)
    print(i)

#enumerate #string p loop 
fruits=["apple","banana","cheeku"]
for i,fruit in enumerate(fruits):
    print(i,fruit)
for ch in "RAG":
    print(ch)  #R,A,G

#Loops
#for
for fruit in fruits:
    print(fruit)

#while
# runs continously until the condition fails

count=0
while count<3:
    print(count)
    count =+1 

# break and continue
for n in range(10):
    if n==3:
        continue #3 skip
    if n==6:
        break    #loop stops
    print(n)     #0 1 2 3 4 5 

# List Comprehension
nums=[1,2,3,4,5]
squares=[n*n for n in nums]
evens=[n for n in nums if n % 2 ==0] 
print(squares)
print(evens)

#RAG CONNECTION
#  "chunks" list of dictionaries 
chunks = [                       
    {"id": 1, "text": "RAG is a technique", "source": "doc1.pdf"},
    {"id": 2, "text": "LLM hallucinates", "source": "doc1.pdf"},
    {"id": 3, "text": "Embeddings are Vectors", "source": "doc2.pdf"},
]


#Keyword Search(Retrieval in simple version)

query="llm"  #search item
results=[]   #empty list here the matching results get stored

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