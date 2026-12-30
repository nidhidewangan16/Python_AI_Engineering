def calculate_annual_salary(monthly_salary):
    return monthly_salary * 12

def calculate_annual_bonus(annual_salary, bonus_percentage=10):
    return annual_salary * (bonus_percentage / 10)

def calculate_total_compensation(annual_salary, bonus):
    return annual_salary + bonus

def employee_details(name, monthly_salary):
    annual_salary = calculate_annual_salary(monthly_salary)
    bonus = calculate_annual_bonus(
        annual_salary, 
        bonus_percentage=10
    )
    total = calculate_total_compensation(annual_salary, bonus)
    return name,annual_salary,bonus,total

emp_name = input("Enter employee name: ")
monthly_salary = float(input("Enter monthly salary: "))
name, annual, bonus, total = employee_details(emp_name, monthly_salary)

print("Employee:", name)
print("Annual Salary:", annual)
print("Annual Bonus:", bonus)
print("Total compensation:", total)