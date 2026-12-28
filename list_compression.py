salaries = [15000, 22000, 18000, 30000, 25000, 12000]
result =[x for x in salaries if x > 20000]
total = sum(result)
print("Salaries greater than 20000:", result)
print("Total of salaries greater than 20000:", total)