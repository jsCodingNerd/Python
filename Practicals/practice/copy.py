with open("abc.txt","r") as sf:
    content = sf.read()

with open("xyz.txt" , "w") as cf : 
    cf.write(content)
    print(content)