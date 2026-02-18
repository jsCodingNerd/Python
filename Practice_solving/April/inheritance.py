class Diploma:
    def getdiploma(self):
        print("I got a diploma")

class CO(Diploma):
    def getdiploma(self):
        print("I am with CO diploma")

class IF(Diploma):
    def getdiploma(self):
        print("I am with IF diploma")

# Creating objects and calling the method
d = Diploma()
c = CO()
i = IF()

d.getdiploma()
c.getdiploma()
i.getdiploma()
