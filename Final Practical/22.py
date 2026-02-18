import matplotlib.pyplot as plt
data = {"saad" : 30, "ahmed" : 40, "ali" : 50}
plt.bar(data.keys(), data.values())
plt.xlabel("Names")
plt.ylabel("Values")
plt.title("Bar Chart Example")
plt.show()