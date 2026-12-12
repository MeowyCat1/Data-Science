import matplotlib.pyplot as plt, pandas as pd

passengers = pd.read_csv("lesson3/titanic.csv")

classes = passengers.value_counts("Pclass")

figure = plt.figure()

figure.add_subplot(1, 2,1)

plt.pie(x=classes, labels=classes.index.to_list(), autopct="%.1f%%")

plt.title("Titanic Passengers by Class")

figure.add_subplot(1,2,2)

bins = [0,10,20,30,40,50,60,70,80,90]

ages = passengers["Age"]

plt.hist(ages, bins)

plt.show()