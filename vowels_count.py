#string concept

word="DATA ANALYST"
count=0

for ch in word:
    if ch.lower() in "aeiou":
        count+=1
print("vowels:",count)        

sentence="I want to become a Data Analyst"
word=sentence.split()
print("total word:",len(word))