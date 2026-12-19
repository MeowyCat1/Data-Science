import pandas as pd, matplotlib.pyplot as plt

titanic = pd.read_csv("lesson3/titanic.csv")

fares = titanic.groupby("Sex")["Fare"].mean()

plt.bar(fares.index, fares)

plt.show()