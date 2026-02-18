with open("abc.txt","a") as file :
    file.write("New data to append.")
with open("abc.txt","r") as file :
    print(file.read())
# Output:    