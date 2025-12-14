import matplotlib.pyplot as plt

speed = [10, 20, 30, 40, 50]
time = [50, 40, 30, 25, 20]

plt.scatter(speed, time)
plt.xlabel("Speed")
plt.ylabel("Time Taken")
plt.title("Negative Correlation Example")

plt.savefig("images/image_4.png")
plt.close()
