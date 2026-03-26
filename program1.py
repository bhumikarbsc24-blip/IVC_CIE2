n = int(input("Enter number: "))
Sum = 0

while n != 0:
    digit = n % 10
    Sum = Sum + digit
    n = n // 10

if str(Sum) == str(Sum)[::-1]:
    print("Palindrome")
else:
    print("Not palindrome")