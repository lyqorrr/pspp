print("Tuple is created in name 'my_tuple'")

my_tuple = ("p", "e", "r", "m", "i", "t")

print("Tuple indexing: ", my_tuple[0])
print("Tuple negative indexing: ", my_tuple[-1])
print("Tuple slicing: ", my_tuple[1:4])

my_tuple = (4, 3, 2, 5, [6, 5])
my_tuple[4][1] = 9
print("New tuple: ", my_tuple)

del my_tuple

print("Tuple deleted")
