def binary_search(arr, start_index, last_index, element):
    while start_index <= last_index:
        mid = (start_index + last_index) // 2  # FIXED

        if element > arr[mid]:
            start_index = mid + 1
        elif element < arr[mid]:
            last_index = mid - 1
        else:
            return mid

    return -1


arr = []
n = int(input("Enter no of elements: "))

for i in range(n):
    b = int(input("Enter element: "))
    arr.append(b)

arr.sort()

print("Sorted array:", arr)

element = int(input("Enter element to search: "))
start_index = 0
last_index = len(arr) - 1

found = binary_search(arr, start_index, last_index, element)

if found == -1:
    print("Element not found")
else:
    print("Element found at index", found)
