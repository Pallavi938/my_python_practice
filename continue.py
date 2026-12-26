salaries = [15000, 25000, 0, 35000, 18000, 0, 40000]
total = 0
count = 0
avg=0
for amount in salaries:
    count+=1
    if amount == 0:
        continue
    total += amount

    avg=total/len(salaries)

print(total)
print(count)
print(avg)


