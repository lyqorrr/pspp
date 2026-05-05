n = int(input("Enter number of elements: "))

a = []
for i in range(1, n + 1):
    b = int(input("Enter element: "))
    a.append(b)

a.sort()
print("Max element:", a[-1])
