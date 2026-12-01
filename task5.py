import matplotlib.pyplot as plt

# Dataset
months = ['Jan', 'Feb', 'Mar', 'Apr', 'May']
sales = [100, 150, 120, 180, 200]

# 1. Line Chart
plt.figure()
plt.plot(months, sales, marker='o')
plt.title("Monthly Sales - Line Chart")
plt.xlabel("Months")
plt.ylabel("Sales")
plt.show()

# 2. Bar Chart
plt.figure()
plt.bar(months, sales)
plt.title("Monthly Sales - Bar Chart")
plt.xlabel("Months")
plt.ylabel("Sales")
plt.show()

# 3. Pie Chart
plt.figure()
plt.pie(sales, labels=months, autopct='%1.1f%%')
plt.title("Monthly Sales - Pie Chart")
plt.show()

# 4. Histogram
plt.figure()
plt.hist(sales, bins=5, edgecolor='black')
plt.title("Sales Distribution - Histogram")
plt.xlabel("Sales")
plt.ylabel("Frequency")
plt.show()

# 5. Scatter Plot
plt.figure()
plt.scatter(months, sales)
plt.title("Monthly Sales - Scatter Plot")
plt.xlabel("Months")
plt.ylabel("Sales")
plt.show()
