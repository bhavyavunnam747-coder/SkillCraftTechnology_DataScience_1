import matplotlib.pyplot as plt

ages = [18, 20, 22, 21, 19, 25, 30, 28, 24, 23,
        35, 40, 29, 31, 27, 26, 32, 38, 45, 50]

plt.hist(ages, bins=5)

plt.title("Age Distribution")
plt.xlabel("Age")
plt.ylabel("Frequency")

plt.show()