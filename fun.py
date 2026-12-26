def test(numbers):
    count=0

    for n in numbers:
        if n % 2==0:
            count+=1
    return count
print(test([12, 7, 8, 15, 20, 23, 30]))  


#Write a function to find the sum of odd numbers in this list:
def test(numbers):
    total=0

    for n in numbers:
        if n % 2 != 0:
            total+=n
    return total
print(test([10, 15, 20, 25, 30, 35]))     

#find smallest number
def find_smallest(numbers):
    smallest = numbers[0]

    for n in numbers:
        if n < smallest:
            smallest = n
        return smallest
print(find_smallest([10, 45, 20, 80, 60, 30])) 


#Find the sum of all numbers greater than 20.
