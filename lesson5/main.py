import pandas as pd, numpy as np, matplotlib.pyplot as plt

data = pd.DataFrame([{"cats": 7, "iq" : 5}, {"cats": 1, "iq" : 2}, {"cats": 89, "iq" : 50}, {"cats": 34, "iq" : 63}, {"cats": 60, "iq" : 90}, {"cats": 5000, "iq" : 150}])

# sCatTer graph

plt.scatter(x=data["cats"], y=data["iq"])

plt.xlabel("Number of Cats")

plt.ylabel("IQ")

plt.title("How more cats make you a genius")

plt.show()

numbers = np.arange(0.0, 20)

squared = numbers ** 2

plt.plot(numbers, squared, marker=".", linestyle="dashdot", color="pink", linewidth=1)

plt.title("y = x^2")

plt.show()

studydata = np.random.default_rng().uniform(0, 6, 5)

print(studydata)

plt.bar(["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], studydata)

plt.xlabel("Days of Week")

plt.ylabel("Hours Studied")

plt.show()