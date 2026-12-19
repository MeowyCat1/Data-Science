import pandas as pd, matplotlib.pyplot as plt

titanic = pd.read_csv("lesson3/titanic.csv")

plt.scatter(titanic["Age"], titanic["Fare"])

plt.show()