emp_name = input("Enter employee name: ")
emp_age = int(input("Enter employee age: "))
monthly_salary = float(input("Enter monthly salary: "))
emp_list = ["Nidhi", "Juhi", "Ram"]

age_check = emp_age >= 18
salary_check = monthly_salary >= 30000

result = age_check and salary_check
print(emp_name, result)
print(emp_name in emp_list)