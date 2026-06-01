# Calculates a student's total exam points
# Midterm is 40% and Final is 60%

last_name = input("Enter your last name: ")
midterm = float(input("Enter your midterm score (0-100): "))
final = float(input("Enter your final exam score (0-100): "))

total_points = (midterm * 0.40) + (final * 0.60)

print("Student:", last_name)
print("Total exam points:", format(total_points, '.2f'))