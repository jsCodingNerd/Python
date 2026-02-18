with open("abc.txt","r") as f1,  open("xyz.txt","w") as f2:
    t1 = f1.read()
    f2.write(t1)
    print("Data copied successfully")