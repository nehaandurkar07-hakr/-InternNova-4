import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

# Create Dataset
data = {
    'Department': ['IT', 'HR', 'IT', 'Sales', 'HR',
                   'Sales', 'IT', 'HR', 'Sales', 'IT'],
    'Age': [22, 25, 23, 30, 28, 35, 24, 27, 32, 26],
    'Salary': [25000, 30000, 28000, 35000, 32000,
               40000, 27000, 31000, 38000, 29000],
    'Experience': [1, 2, 1, 4, 3, 5, 2, 3, 4, 2]
}

df = pd.DataFrame(data)

# 1. Count Plot
plt.figure()
sns.countplot(x='Department', data=df)
plt.title("Department Count Plot")
plt.show()

# 2. Box Plot
plt.figure()
sns.boxplot(x='Department', y='Salary', data=df)
plt.title("Salary Distribution - Box Plot")
plt.show()

# 3. Heatmap
plt.figure()
sns.heatmap(df[['Age', 'Salary', 'Experience']].corr(),
            annot=True, cmap='coolwarm')
plt.title("Correlation Heatmap")
plt.show()

# 4. Pair Plot
sns.pairplot(df[['Age', 'Salary', 'Experience']])
plt.show()
