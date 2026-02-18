f1 = open("abc.txt","w")
l = ["Hello\n","World\n","Welcome\n"]
f1.writelines(l)
f1.close()

f1 = open("abc.txt","a")
f1.write("Python\n")
f1 = open("abc.txt", "r")
print(f1.read())
f1.close()
