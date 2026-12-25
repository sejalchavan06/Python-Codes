n = int(input("Enter a number: "))
num = 0

for i in range(1, n + 1):
    if n % i == 0:
        num = num + 1

if num == 2:
    print("Prime Number")
else:
    print("Not Prime Number")