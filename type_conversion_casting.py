emp_name = input("Enter employee name: ")
monthly_salary = float(input("Enter monthly salary: "))

annual_salary = monthly_salary * 12
annual_bonus = annual_salary * 0.10
annual_compensation = annual_salary + annual_bonus

print("Employee Name:", emp_name)
print("Monthly Salary:", monthly_salary)
print("Annual Salary:", annual_salary)
print("Annual Bonus:", annual_bonus)
print("Total Compensation:", annual_compensation)