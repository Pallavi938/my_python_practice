employee_data = (
    ("Pallavi", 25000),
    ("Rahul", 30000),
    ("Sneha", 18000),
    ("Amit", 35000),
    ("Priya", 22000)
)

total_salary = 0
count = 0
salaries = []

# Loop through employee data
for name, salary in employee_data:
    print(name, salary)

    total_salary += salary
    salaries.append(salary)

    if salary >= 25000:
        count += 1

# Calculations
avg_salary = total_salary / len(employee_data)
highest_salary = max(salaries)

print("Total salary:", total_salary)
print("Average salary:", avg_salary)
print("Highest salary:", highest_salary)
print("Employees earning 25000 or more:", count)