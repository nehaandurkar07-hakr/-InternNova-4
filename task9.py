import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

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

# Department-wise Average Salary
avg_salary = df.groupby('Department')['Salary'].mean()

print("Department-wise Average Salary:")
print(avg_salary)

# Department-wise Employee Count
employee_count = df['Department'].value_counts()

print("\nDepartment-wise Employee Count:")
print(employee_count)

# Visualization
avg_salary.plot(kind='bar', title='Average Salary by Department')
plt.xlabel("Department")
plt.ylabel("Average Salary")
plt.show()
