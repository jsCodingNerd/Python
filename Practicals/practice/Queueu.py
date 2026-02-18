Queue = []
while True:
	n = int(input("Enter 1 to push, 2 to pop and 3 to exit the program : "))
	if n == 1:
		num = int(input("Enter a number : "))
		Queue.append(num)
		print(f"{num} added to the queue")
	if n == 2:
		a = Queue.pop(0)
		print(f"Popped {a}")
	if n == 3:
		print("Exiting the program")
		break
