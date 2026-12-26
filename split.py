sentence = "Python is easy. Python is powerful. I love Python."
count=0
word=sentence.split()

for word in sentence:
    if word == "python":
        count+=1
print(count)