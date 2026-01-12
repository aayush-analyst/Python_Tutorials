# Exception Handling

result = None
a = input("Number 1: ")
b = float(input("Number 2: "))

try:
    result = a/b
except TypeError as e:
    print("TypeError: ",e)

print("Result: ",result)
print("End")