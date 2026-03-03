num = int(input("Enter a number: "))

temp = num
reverse_num = 0

while temp > 0:
    digit = temp % 10
    reverse_num = (reverse_num * 10) + digit
    temp //= 10

if num == reverse_num:
    print("It is a palindrome")
else:
    print("It is Not a palindrome")
