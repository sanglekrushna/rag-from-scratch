#Open 
# with open("sample.txt","r",encoding="utf-8") as f:
#     content=f.read()

# print(content)

# #Ways to Read a File
# with open("sample.txt", "r", encoding="utf-8") as f:
#     text = f.read()          #whole file in one string

# with open("sample.txt","r",encoding="utf-8") as f:
#     lines=f.readlines()      #clean output(lines ki list)

# with open("sample.txt","r",encoding="utf-8") as f:
#     for line in f:           #one by one line(best for big files)
#         print(line.strip())  #strip() removes \n

# #Ways to Write in a File

# with open("output.txt","w",encoding="utf-8") as f:
#     f.write("Learning RAG\n")
#     f.write("First Learn Python\n")

# with open("output.txt","a",encoding="utf-8") as f:
#     f.write("Foundations are important\n")

#File Path

from pathlib import Path
base= Path(__file__).parent
file_path=base/"sample.txt"

print(file_path.exists())                #True/False
text=file_path.read_text(encoding="utf-8")


#JSON

import json 

data={
    "name":"Krushna",
    "skills":["RAG"],
    "age":20
}

#Python Object ->JSON File

with open("data.json","w",encoding="utf-8") as f:
    json.dump(data,f,indent=4)

#JSON file-> Python Object
with open("data.json","r",encoding="utf-8") as f:
    loaded=json.load(f)

print(loaded["name"])
print(loaded["skills"][0])

#Read all Files from Folder

from pathlib import Path
folder=Path("docs")

for file in folder.glob("*.txt"):
    text=file.read_text(encoding="utf-8")
    print(file.name,len(text))