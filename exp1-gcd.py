n1 = int(input("Enter the first number: "))
n2 = int(input("Enter the second number: "))

rem = n1 % n2

while rem != 0:
    n1 = n2
    n2 = rem
    rem = n1 % n2

print("The GCD is:", n2)
