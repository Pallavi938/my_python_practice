salaries = [15000, 20000, 25000, 30000]
result = list(map(lambda x: x+3000 ,filter(lambda x: x > 20000 ,salaries)))
print(result)


##result = list(filter(lambda x: x >= 75, scores))

#avg_scores = sum(result) / len(result)

#print("Selected Scores:", result)
#print("Average Score:", avg_scores)