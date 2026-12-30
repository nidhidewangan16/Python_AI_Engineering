emp_name = input("Enter employee name: ")
emp_score = int(input("Enter score: "))
emp_experience = int(input("Enter years of experience: "))

if emp_score >= 90 and emp_score <= 100:
    performance = "Excellent"
elif emp_score >= 75:
    performance = "Good"
elif emp_score >= 60:
    performance = "Average"
else:
    performance = "Needs Improvement"

if emp_score >= 85 and emp_experience >= 3:
    promotion = "Eligible"
else:
    promotion = "Not eligible"

print("Employee:", emp_name)
print("Performance:", performance)
print("Promotion:", promotion)