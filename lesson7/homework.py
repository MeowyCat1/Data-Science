import pandas as pd, matplotlib.pyplot as plt, numpy as np

studentdata = pd.DataFrame([("Netball", 15), ("Football", 17), ("Badminton", 18)])

plt.bar(x=studentdata[0], height= studentdata[1])

plt.xlabel("Sports")

plt.ylabel("Number of students")

plt.show()

cities = pd.DataFrame([("London", 56), ("Madrid", 32), ("Paris", 41), ("Beijing", 65), ("Dehli", 71)])

plt.barh(cities[0], cities[1])

plt.ylabel("Cities")

plt.xlabel("Population in millions")

plt.show()

studentmarks = pd.DataFrame([(9,7), (5, 8), (6, 2), (4, 9)])

plt.bar(x=studentmarks.index-0.2, height=studentmarks[0], width= 0.5)
plt.bar(x=studentmarks.index + 0.2, height=studentmarks[1], width=0.5)

plt.xlabel("Student")

plt.ylabel("Grade")

plt.legend(("Maths", "Science"))

plt.show()