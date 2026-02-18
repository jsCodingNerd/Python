class car:
	def __init__(self,carName,carColour):
		self.Name = carName
		self.Colour = carColour
	
	def get_info(self):
		self.Name = input("Enter the name of car : ")
		self.Colour = input("Enter car colour : ")

	def display(self):
		print(f"The name of the car is {self.Name} and colour of the car is {self.Colour}.")

c1 = car("", "")
c1.get_info()
c1.display()