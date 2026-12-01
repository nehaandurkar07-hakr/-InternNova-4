import statistics

marks = [45, 50, 55, 60, 60, 65, 70, 75, 80, 90]

variance = statistics.variance(marks)
std_deviation = statistics.stdev(marks)

print("Marks:", marks)
print("Variance:", variance)
print("Standard Deviation:", std_deviation)
