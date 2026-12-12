import matplotlib.pyplot as plt

days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]

magic = [8,9,10,11,12]

chaoscausing = [8,7,7,6,6]

donkeyriding = [8,8,7,7,6]

plt.stackplot(days, magic, chaoscausing, donkeyriding, labels=["Magic", "Chaos Causing", "Donkey Riding"])

plt.xlabel("Days of Week")

plt.ylabel("Hours spent")

plt.legend()

plt.show()