import statistics

marks = [45, 50, 55, 60, 60, 65, 70, 75, 80, 90]

mean = statistics.mean(marks)
median = statistics.median(marks)
mode = statistics.mode(marks)

print("Marks:", marks)
print("Mean:", mean)
print("Median:", median)
print("Mode:", mode)
