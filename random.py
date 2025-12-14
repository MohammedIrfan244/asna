import matplotlib.pyplot as plt
import numpy as np

x = np.arange(1, 11)
y = [12, 5, 9, 14, 8, 10, 6, 13, 7, 11]

plt.scatter(x, y)
plt.xlabel("Input Values")
plt.ylabel("Output Values")
plt.title("Scatter Plot with Sample Data")

plt.savefig("images/image_2.png")
plt.close()
