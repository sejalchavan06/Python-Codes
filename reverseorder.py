def reverse(n):
    for i in range(n, 0, -1):
        print(i, end=" ")

n = int(input("Enter number: "))

reverse(n)