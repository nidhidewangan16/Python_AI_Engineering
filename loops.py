emp_list = ["A", "B", "C", "D", "E"]
emp_salary = [1000, 2000, 3000, 4000, 5000]

total_salary = 0

for emp, sal in zip(emp_list, emp_salary):
    if sal < 3000:
        continue

    annual_salary = sal * 12
    print(emp, sal, annual_salary)

for sal in emp_salary:
    total_salary += sal

print("Total monthly salary:", total_salary)