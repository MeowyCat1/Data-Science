import matplotlib.pyplot as plt

figure = plt.figure()

figure.add_subplot(1, 2, 1)

plt.scatter([2,4,6],[3,4.3,5])

plt.title("nice little scatter graph :)")

figure.add_subplot(1,2, 2)

plt.title("The Pie Chart of Doom")

plt.pie(x=[2,5,45])

plt.show()