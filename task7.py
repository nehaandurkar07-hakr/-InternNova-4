import pandas as pd

# Create Dataset
data = {
    'Name': ['Amit', 'Neha', 'Rahul', 'Priya', 'Sneha', 'Amit'],
    'Age': [22, 25, None, 24, 28, 22],
    'Salary': [25000, 30000, 35000, None, 40000, 25000],
    'Department': ['IT', 'HR', 'IT', 'Sales', 'HR', 'IT']
}

df = pd.DataFrame(data)

print("Original Dataset:")
print(df)

# Data Inspection
print("\nNumber of Rows and Columns:")
print(df.shape)

print("\nColumn Names:")
print(df.columns)

print("\nData Types:")
print(df.dtypes)

print("\nStatistical Summary:")
print(df.describe())

# Data Cleaning
print("\nMissing Values:")
print(df.isnull().sum())

# Handle Missing Values
df['Age'] = df['Age'].fillna(df['Age'].median())
df['Salary'] = df['Salary'].fillna(df['Salary'].median())

# Remove Duplicate Records
df = df.drop_duplicates()

# Display Cleaned Dataset
print("\nCleaned Dataset:")
print(df)

print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

print("\nDuplicate Records After Cleaning:")
print(df.duplicated().sum())
