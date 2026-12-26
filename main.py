sales = [5000,2000,8000,5000,3000,9000,2000]
total_sales=sum(sales)
avg_sales = sum(sales)/len(sales)
unique_sales = set(sales)
sorted_sales = sorted(unique_sales )

print('sum:',total_sales)
print('avg:',avg_sales)
print("unique sales value:",unique_sales)
print("highest sales:",sorted_sales[-1])
print(" second_highest sales:",sorted_sales[-2])
print("number of time:",sales.count(5000))


marks=[45,80,80,90,75,75,65]
unique_marks=set(marks)
sorted_marks=sorted(unique_marks,reverse=True)
print("third highest value:",sorted_marks[2])
print("counting score 80:",marks.count(80))