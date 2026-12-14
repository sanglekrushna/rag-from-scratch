# Day 01: Variables, Data Types aur Strings

name = "RAG"          # string
age = 20              # int (poora number)
height = 5.7          # float (decimal)
is_student = True     # bool (True ya False)

print(age, name, height, is_student)
print(type(age))      # <class 'int'>

text = "RAG is a powerful Technique"

print(len(text))          # characters count
print(text.upper())       # uppercase
print(text.lower())       # lowercase
print(text[0:3])          # slicing -> RAG
print(text.split(" "))    # ['RAG', 'is', 'a', 'powerful', 'Technique']
print(text[:-1])          # last character remove karega
print(text[::-1])         # reverse the whole string 

# f-string: variable ko string ke andar daalna
language = "python"
print(f"I'm learning {language} for RAG")