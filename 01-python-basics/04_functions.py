def greet():
    print("Hello,RAG Learner!")
greet()
greet() #run when called

def greet(name):
    print(f"Hello,{name}!")
greet(input("Enter your name:"))

#two or more than two parameters

def add(a,b):
    print(a+b)
a= int(input("Enter First Number:"))
b= int(input("Enter Second Number:"))
add(a,b)

def greet(name,language="python"):
    print(f"{name} is learning {language}")

greet(input("Enter your Name:"))
greet("Krushna","RAG") #override 

#Keyword arguments(Naam se pass karna)
greet(language="LLMs", name="Krushna")   # order doesn't matters


#RETURN
def add(a,b):
    return a+b #return k baad function wahi khatam hojata hai
a=int(input("Enter 1st Number:"))
b=int(input("Enter 2nd Number:"))
result=add(a,b)
print(result)

def min_max(numbers):
    return min(numbers),max(numbers)

low , high =min_max([4,9,1])
print(low,high)

#SCOPE

def test():
    x=10     #local variable
    print(x)
test()
#print(x) #nameError aayega function k bahar nhi likhte(call karne se pehle likho)

#args* and **kwargs

def total(*numbers):
    return sum(numbers)
print(total(34,56,7,82,3))

def show (**info):
    print(info)

show(name="Krushna",City="Pune")  #{'name': 'Krushna', 'City': 'Pune'}

#lamba (small function)
square = lambda x: x * x
print(square(5))      # 25

words = ["rag", "llm", "embedding"]
print(sorted(words, key=lambda w: len(w)))   # length ke hisaab se sort