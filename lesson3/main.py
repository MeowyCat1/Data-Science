import pandas as pd
pd.set_option('display.max_columns', None)

passengers = pd.read_csv("lesson3/titanic.csv")

print(passengers.head(12))

print(passengers.tail(3))

passengers.info()

print(passengers.describe())

print(passengers[passengers["Siblings/Spouses Aboard"] == 8])

print(passengers["Fare"].mean())

print(passengers[(passengers["Age"] > 18) & (passengers["Sex"] == "male")])

print(passengers[(passengers["Age"] > 18) | (passengers["Pclass"] == 1)])