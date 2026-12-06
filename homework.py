import pandas as pd
import matplotlib.pyplot as plt

irises = pd.read_csv("lesson4/iris.csv")

plt.scatter(x=irises["sepal_length"], y=irises["petal_length"], marker=".")

plt.xlabel("Sepal Length (cm)")

plt.ylabel("Petal Length (cm)")

plt.title("The relation between Sepal and Petal Length")

plt.show()