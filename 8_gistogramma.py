import matplotlib.pyplot as plt

ballar = [55, 62, 68, 70, 71, 74, 75, 78, 80, 82, 85, 86, 88, 91, 95]

plt.hist(ballar, bins=5, color="skyblue", edgecolor="black")
plt.xlabel("Ball")
plt.ylabel("Talabalar soni")
plt.title("Ballar taqsimoti - Qurbonova Iroda")
plt.show()
