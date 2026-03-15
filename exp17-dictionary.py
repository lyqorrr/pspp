my_dict: dict[int, int] = {1: 1, 2: 4, 3: 9, 4: 16, 5: 20}
print(f"\nNew dictionary is created in the name: my_dict\n{my_dict}")
my_dict[5] = 25
print(f"\nChange an element in the dictionary:\n{my_dict}")
my_dict[6] = 36
print(f"\nAdd an element in the dictionary:\n{my_dict}")
print(f"\nRemove the arbitary element from the dictionary {my_dict.pop(5)}")
print(f"\nRemove the element 5 using .pop:\n{my_dict}")
del my_dict[6]
print(f"\nDelete the element 6 using del keyword:\n{my_dict}")
