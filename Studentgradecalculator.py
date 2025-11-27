marks = []

for i in range(5):
    m = float(input(f"Enter marks of subject {i+1}: "))
    marks.append(m)

total = sum(marks)
percent = total / 5

print("Total =", total)
print("Percentage =", percent)

if percent >= 90:
    print("Grade: A+")
elif percent >= 75:
    print("Grade: A")
elif percent >= 60:
    print("Grade: B")
else:
    print("Grade: C")