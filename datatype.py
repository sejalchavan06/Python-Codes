
no = int(input("Enter a value: "))

print("Data Type:", type(no))
print("Memory Address:", id(no))
print("Size:", no.__sizeof__(), "bytes")


s = "Python"
print(id(s))

s = s + "3"
print(id(s))