print(10 / 0)
try:
    print(10 / 0)
except:
    print("anything is wrong")

print("still program runs")

try:
    number = int("abc")
except ValueError:
    print("No,not text")