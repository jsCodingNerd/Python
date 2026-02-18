import matplotlib.pyplot as plt
data = {"saad":87.7,"rehan:":86,"Swalehs":83}
plt.bar(data.keys(),data.values())
plt.xlabel("Names")
plt.ylabel("values")
plt.show()