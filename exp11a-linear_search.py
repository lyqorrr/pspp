a = []
n = int(input("Enter number of elements: "))
for i in range(1, n+1):
    b = int(input("Enter element: "))
    a.append(b)
x = int(input("Enter element to search: "))
found = False
for i in range(len(a)):
    if a[i] == x:
        found = True
        print("Element found at index", i)
        break
if (found == False):
    print("Element not found")
