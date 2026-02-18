#Multilevel Inheritance
class A:
	def display_A(self):
		print("Display_A method of class A")
class B(A):
	def display_B(self):
		print("Display_B method of class B")
class C(B):
	def display_C(self):
		print("Display_C method of class C")
b1 = C()
b1.display_A()
b1.display_B()
b1.display_C()