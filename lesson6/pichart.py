import matplotlib.pyplot as plt

plt.pie(x=[10, 50, 30, 10], labels=["Bob", "Jennifer", "Stanley", "Elizabeth"], explode=[0, 0, 0, 0.2], autopct="%.1f parts per one hundred ☕️☕️")

plt.title("Percentage of points scored by person")

plt.show()