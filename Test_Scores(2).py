# Calculates the total score from two exams (again?)
# Exam 1 is worth 60% and Exam 2 is worth 40%

exam1 = float(input("Enter your first exam score: "))
exam2 = float(input("Enter your second exam score: "))

total = (exam1 * 0.60) + (exam2 * 0.40)

print("Your total score is:", format(total, '.2f'))