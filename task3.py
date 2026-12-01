import pandas as pd

# Correlation
data = {
    'Study_Hours': [1, 2, 3, 4, 5],
    'Marks': [40, 50, 60, 70, 80]
}

df = pd.DataFrame(data)

correlation = df['Study_Hours'].corr(df['Marks'])

print("Correlation:", correlation)

if correlation > 0:
    print("Relationship: Positive Correlation")
elif correlation < 0:
    print("Relationship: Negative Correlation")
else:
    print("Relationship: No Correlation")

# Probability
total_outcomes = 6
favourable_outcomes = 3

probability = favourable_outcomes / total_outcomes

print("Probability:", probability)
print("Probability Percentage:", probability * 100, "%")
