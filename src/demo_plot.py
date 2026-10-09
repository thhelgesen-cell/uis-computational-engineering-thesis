import matplotlib.pyplot as plt

x = [1, 2, 3, 4, 5]
y = [2, 4, 3, 7, 9]

plt.plot(x, y, marker="o")
plt.xlabel("Time")
plt.ylabel("Measurement")
plt.title("Example Measurement Data")
plt.savefig("figures/demo_plot.png", dpi=300)
plt.close()