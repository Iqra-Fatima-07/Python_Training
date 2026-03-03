num = int(input("Enter a number: "))
print("The multiplication table of", num, " is:")
for i in range(1, 10):
    print(num, "X", i, "=", num * i)
    