print("List is created in the name list")
list = ['p', 'e', 'r', 'm', 'i', 't']
print("List created", list)
print("List indexing", list[0])
print("List negative indexing", list[-1])
print("List slicing", list[1:4])
list = ['p', 'e', 'r', 'm', 'i', 't']
print("Given list", list)
list[0] = 2
print("List changing", list)
list[1:4] = [1, 2, 3]
print("List changing", list)
list.append(['add', 'sub'])
print("List appending", list)
list = ['p', 'e', 'r', 'm', 'i', 't']
print("Given list", list)
list.remove('p')
print("List removing", list)
list = ['p', 'e', 'r', 'm', 'i', 't']
print("Given list", list)
list[2:5] = []
print("List delete", list)
