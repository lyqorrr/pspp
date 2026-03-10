def reverse(str):
    string = ""

    for i in str:
        string = i + string

    return string


str = input("Enter the string: ")
print("Original string is: ", str)
print("The reversed string is: ", reverse(str))
