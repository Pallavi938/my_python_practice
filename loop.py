sales = [5000, 12000, 8000, 15000, 3000, 10000]

total = 0
count = 0
highest = sales[0]
lowest = sales[0]
high_sales_count = 0

for amount in sales:
    # Total sales
    total += amount

    # Count records
    count += 1

    # Highest sales
    if amount > highest:
        highest = amount

    # Lowest sales
    if amount < lowest:
        lowest = amount

    # Count sales greater than 8000
    if amount > 8000:
        high_sales_count += 1

average = total / count

print("Total Sales:", total)
print("Average Sales:", average)
print("Highest Sales:", highest)
print("Lowest Sales:", lowest)
print("Sales above 8000:", high_sales_count)