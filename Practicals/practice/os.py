import os
if os.path.exists("example.txt"):
    with open("abc.txt", "r") as file:
        print(file.read())
else:
    print("File does not exist.")