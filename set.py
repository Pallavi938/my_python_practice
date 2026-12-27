customer_ids = [101, 102, 101, 103, 104, 102, 105, 103]

# Convert list into set
unique_ids = set(customer_ids)

# Print unique IDs
print("Unique IDs:", unique_ids)

# Count unique customers
print("Total customers:", len(unique_ids))

# Add new customer
unique_ids.add(106)

print("After adding 106:", unique_ids)

# Check customer ID
print("105 exists:", 105 in unique_ids)
