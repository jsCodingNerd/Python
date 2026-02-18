class Employee:
	def __init__(self,name,salary,department):
		self.name = name
		self.salary = salary
		self.department = department
	def get_info(self):
		self.name = input("Enter the name :")
		self.department = input("Enter the department name :")
		self.salary = input("Enter the salary :")
	def display(self):
		print(f"The name of the employee is {self.name}, his department is {self.department}  and his salary is{ self.salary}")
	
emp = Employee(name,salary,department)
emp.get_info()
emp.display()
	

	