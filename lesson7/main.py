import pandas as pd, matplotlib.pyplot as plt, numpy as np

titanic = pd.read_csv("lesson3/titanic.csv")

survived = titanic.groupby(["Pclass", "Survived"]).size().unstack()
print(survived)

x = np.arange(len(survived.index)) + 1

print(x)
plt.bar(x-.17,survived[0], 0.17, label = "Not survived")
plt.bar(x+.17,survived[1], 0.17, label = "Survived")

plt.legend()

plt.show()