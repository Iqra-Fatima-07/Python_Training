num = int(input("Enter a number: "))

tuple = num
reverse_num = 0

while tuple > 0:
    digit = tuple % 10
    reverse_num = (reverse_num * 10) + digit
    tuple //= 10

if num == reverse_num:
    print("It is a palindrome")
else:
    print("It is Not a palindrome")