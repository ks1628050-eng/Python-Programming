# Write a Python program to plot line chart, bar chart, pie chart, scatter chart, histogram for two different arrays as input.

import numpy as np
import matplotlib.pyplot as plt

# Sample arrays (you can change these values)
x = np.array([1, 2, 3, 4, 5])
y = np.array([10, 20, 25, 30, 40])

# Line Chart
plt.figure(figsize=(10, 6))
plt.subplot(2, 3, 1)
plt.plot(x, y, marker='o')
plt.title('Line Chart')
plt.xlabel('X')
plt.ylabel('Y')

# Bar Chart
plt.subplot(2, 3, 2)
plt.bar(x, y)
plt.title('Bar Chart')
plt.xlabel('X')
plt.ylabel('Y')

# Pie Chart (using y values)
plt.subplot(2, 3, 3)
plt.pie(y, labels=x, autopct='%1.1f%%')
plt.title('Pie Chart')

# Scatter Chart
plt.subplot(2, 3, 4)
plt.scatter(x, y, color='red')
plt.title('Scatter Chart')
plt.xlabel('X')
plt.ylabel('Y')

# Histogram (using y values)
plt.subplot(2, 3, 5)
plt.hist(y, bins=5, color='green', edgecolor='black')
plt.title('Histogram')
plt.xlabel('Y values')
plt.ylabel('Frequency')

plt.tight_layout()
plt.show()
