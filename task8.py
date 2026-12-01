import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Create Dataset
data = {
    'Age': [22, 25, 23, 30, 28, 35, 24, 27, 32, 26],
    'Salary': [25000, 30000, 28000, 35000, 32000,
               40000, 27000, 31000, 38000, 29000],
    'Experience': [1, 2, 1, 4, 3, 5, 2, 3, 4, 2]
}

df = pd.DataFrame(data)

# Correlation Analysis
correlation = df.corr()

print("Correlation Matrix:")
print(correlation)

# Heatmap Visualization
plt.figure(figsize=(7, 5))
sns.heatmap(correlation, annot=True, cmap='coolwarm')
plt.title("Correlation Analysis Heatmap")
plt.show()

# Display Insights
print("\nInsights:")

print("1. Salary generally increases with Experience.")
print("2. Employees with higher Experience tend to earn higher salaries.")
print("3. Age and Experience show a positive relationship.")