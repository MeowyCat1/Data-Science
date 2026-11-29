import pandas

iris = pandas.read_csv("lesson4/iris.csv")

print(iris.describe())

print(iris["species"].value_counts())

print(iris["petal_length"].max())

print(iris.max())

print(iris.groupby("species")["sepal_width"].describe())

print(iris[iris["petal_width"] < 1])

print(iris.value_counts())

print(iris[iris["species"] == "versicolor"])