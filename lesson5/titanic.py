import pandas as pd, matplotlib.pyplot as plt

dataset = pd.read_csv("lesson3/titanic.csv")

sexcount = dataset["Sex"].value_counts()

plt.bar(sexcount.index.str.capitalize(), sexcount)

plt.xlabel("Sex")

plt.ylabel("Number of passengers")

plt.show()