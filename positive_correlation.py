import matplotlib.pyplot as plt

study_hours = [1, 2, 3, 4, 5, 6, 7]
marks = [35, 40, 50, 60, 65, 75, 85]

plt.scatter(study_hours, marks)
plt.xlabel("Study Hours")
plt.ylabel("Marks Obtained")
plt.title("Positive Correlation: Study Hours vs Marks")

plt.savefig("images/image_3.png")
plt.close()
