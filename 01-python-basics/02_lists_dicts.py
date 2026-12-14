# Lists and Dictionaries

#  ------ LIST ------

# fruits= ["apple", "banana","mango"]
# numbers=[10,20,30,40]
# mixed=["RAG",2024,5.7,True]

# print(fruits)
# print(len(fruits))  #3

# # Indexing and Slicing 
# print(fruits[0])     #apple
# print(fruits[-1])    #-1 for last item
# print(fruits[0:2])   #['apple', 'banana']

# # Changes (list is mutable)
# # fruits.append("orange")     #adds in the last 
# # fruits.insert(1,"grapes")   #adds at index 1 
# # fruits.remove("banana")     #removes banana
# # last=fruits.pop()           #removes last item
# # fruits[0]="kiwi"

# # print(fruits)

# # Useful Functions
# print(sum(numbers),max(numbers),min(numbers))
# numbers.sort()  #sort in ascending order
# print(numbers)
# print("apple" in fruits) #True/False


# # Loop
# for fruit in fruits:
#     print(fruit)  #fruits 

# for i,fruit in enumerate(fruits): #print with their index in front of them
#     print(i,fruit)




# # ------ DICTIONARY ------
# student ={
#     "name":"RAG",
#     "age":20,
#     "city":"Pune"

# }

# print(student["name"])
# print(student.get("phone"))  #no error (none) 

# student["age"]=21 #value changes
# student["course"]="Python" #new key
# del student["city"]        #removes key

# print(student.keys())      #dict_keys
# print(student.values())

# for key, value in student.items():
#     print(key,":",value)   #keys and their values


# -------- LIST OF DICTIONARIES (RAG STRUCTURE) --------
# chunks= [

#     {"id":1,"text":"RAG is a Technique", "source":"doc1.pdf"},
#     {"id":2,"text":"LLM Hallucinates", "source":"doc1.pdf"},
#     {"id":3,"text":"Embeddings are Vector", "source":"doc2.pdf"},
# ]

# for chunk in chunks:
#     print(f"Chunk{chunk['id']}:{chunk['text']}") #displays chunk wise with id and text in them


# #-------- TUPLE and SET --------
# point=(10,20)            #tuple:cannot be changed
# tags={"rag","llm","rag"} #set:duplicate gets removed
# print(point[0:2],tags)


#-------- RAG Preview:Divide text into Chunks --------
document="RAG is a technique which gives external data to LLM's."
chunk_size= 20

doc_chunks=[]
for i in range(0, len(document), chunk_size):
    doc_chunks.append(document[i:i + chunk_size])# String slicing — i se i+20 tak ka piece uthata hai

print(doc_chunks)