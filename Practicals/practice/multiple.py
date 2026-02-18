with open("abc.txt","w") as file:
    file.writelines("This allows me to write multiple lines at onece."
    "This is the second line"
    "This is the third one "
    "and this is fourth and final one."
    "Goodbye.")
    content = file.read()
    print(content)