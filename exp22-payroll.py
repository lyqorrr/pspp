class Employee:
    def __init__(self, name: str, emp_id: str, salary: int, department: str) -> None:
        self.name = name
        self.id = emp_id
        self.salary = salary
        self.department = department

    def calculat_salary(self, salary: int, hours_worked: int) -> None:
        overtime: int = 0
        if hours_worked > 50:
            overtime = hours_worked - 50
        self.salary += overtime * (self.salary / 50)

    def assign_dept(self, emp_department: str) -> None:
        self.department = emp_department

    def print_emp_details(self) -> None:
        print("\nName: ", self.name)
        print("Id: ", self.id)
        print("Salary: ", self.salary)
        print("Department: ", self.department)
        print("----------------------------------------")


employee1: Employee = Employee("ADAMS", "E7876", 50000, "Accounting")
employee2: Employee = Employee("JONES", "E7499", 45000, "Research")
employee3: Employee = Employee("MARTIN", "E7900", 50000, "Sales")
employee4: Employee = Employee("SMITH", "E7698", 55000, "Operations")

print("Original employee details: ")

employee1.print_emp_details()
employee2.print_emp_details()
employee3.print_emp_details()
employee4.print_emp_details()

employee1.assign_dept("Operations")
employee4.assign_dept("Sales")
employee2.calculat_salary(45000, 52)
employee4.calculat_salary(45000, 60)

print("Updated employee details")

employee1.print_emp_details()
employee2.print_emp_details()
employee3.print_emp_details()
employee4.print_emp_details()
