class Student:
    def __init__(self, name: str, rollno: int, m1: int, m2: int) -> None:
        self.name = name
        self.rollno = rollno
        self.m1 = m1
        self.m2 = m2

    def accept(self, name: str, rollno: int, marks1: int, marks2: int) -> None:
        ob: Student = Student(name, rollno, marks2, marks2)
        ls.append(ob)

    def display(self, ob) -> None:
        print("Name: ", ob.name)
        print("RollNo: ", ob.rollno)
        print("Marks1: ", ob.m1)
        print("Marks2: ", ob.m2)
        print()

    def search(self, rn: int) -> None:
        self.index = -1
        for i in range(len(ls)):
            if ls[i].rollno == rn:
                self.index = i
                break

    def delete(self, rn: int) -> None:
        obj.search(rn)
        if obj.index != -1:
            del ls[obj.index]

    def update(self, rn: int, No: int):
        obj.search(rn)
        if obj.index != -1:
            roll: int = No
            ls[obj.index].rollno = roll


ls = []

obj: Student = Student("", 0, 0, 0)

print("\nOperations")
print("1. Accept student details")
print("2. Display student details")
print("3. Search student details")
print("4. Delete student details")
print("5. Update student details")
print("6. Exit")

obj.accept("A", 1, 100, 100)
obj.accept("B", 2, 90, 90)
obj.accept("C", 3, 80, 80)

print("\nList of Students\n")

obj.search(2)

if obj.index != -1:
    obj.display(ls[obj.index])

obj.delete(2)

print(len(ls))
print("List after deletion")

for i in range(len(ls)):
    obj.display(ls[i])

obj.update(3, 2)

print(len(ls))
print("List after updation")

for i in range(len(ls)):
    obj.display(ls[i])

print("Thank You!")
