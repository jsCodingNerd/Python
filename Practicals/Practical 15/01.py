class Employee:
    def __init__(self,name,department,salary):
        self.name = name
        self.department = department
        self.salary = salary
    def display_info(self):
        print(f"Employee Name : {self.name}")
        print(f"Employee Department : {self.department}")
        print(f"Employee Salary : {self.salary}")

emp1 = Employee("John Doe", "Finance", 75000)
emp1.display_info()