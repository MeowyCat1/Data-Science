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

print(f"First class max: £{passengers[passengers["Pclass"] == 1]["Fare"].max()}")

print(f"Second class max: £{passengers[passengers["Pclass"] == 2]["Fare"].max()}")

print(f"Third class max: £{passengers[passengers["Pclass"] == 3]["Fare"].max()}")

print(f"Male passengers: {len(passengers[passengers['Sex'] == "male"])}")

print(f"Female passengers: {len(passengers[passengers['Sex'] == "female"])}")

print(passengers["Sex"].value_counts())

print(passengers["Pclass"].value_counts())

print(passengers.groupby("Sex").describe())

print(passengers[passengers["Fare"] == 0])

print(passengers.groupby("Pclass")["Age"].max())

print(passengers[passengers["Age"] > 35])

# loc

print(passengers.loc[passengers["Age"] > 18, "Name"])

print(passengers.iloc[5:20:2, 0:5])

edited = passengers.copy()

edited.iloc[5:20:2, 2] = "The Great and mighty Sir Borgle Bangle Bob the Millionth"

print(edited.iloc[5:20:2, 0:5])

edited["Discount"] = edited["Fare"] * 0.1

edited = edited.rename(columns={"Fare" : "Moneeeey"})

edited = edited.sort_values(by="Moneeeey")

edited["Name"] = edited["Name"].str.lower()

edited["Firstname"] = edited["Name"].str.split(" ").str[1]
edited["Surname"] = edited["Name"].str.split(" ").str[-1]

edited.to_html("lesson3/edited.html")

edited.to_csv("lesson3/edited.csv")

print(passengers.groupby("Sex")["Fare"].describe())