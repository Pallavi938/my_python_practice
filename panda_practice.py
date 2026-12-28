
import pandas as pd

data = {
    "Name": ["Pallavi", "Rahul", "Sneha", "Amit", "Priya"],
    "Department": ["IT", "HR", "IT", "Sales", "HR"],
    "Salary": [25000, 30000, 18000, 35000, 22000]
}

df = pd.DataFrame(data)

# 1. First five rows
print(df.head())

# 2. Rows and columns
print("Shape:", df.shape)

# 3. Select Name and Salary
print(df[["Name", "Salary"]])

# 4. Salary greater than 25000
print(df[df["Salary"] > 25000])

# 5. Highest salary first
sorted_salary = df.sort_values("Salary", ascending=False)
print(sorted_salary)

# 6. Average salary
print("Average salary:", df["Salary"].mean())

# 7. Department-wise average salary
print(df.groupby("Department")["Salary"].mean())
