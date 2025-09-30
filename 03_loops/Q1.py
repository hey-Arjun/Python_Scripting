# Count Positive number 
numbers = [1,2,3,5,-4,-7,-3,7,3,1,5]
positive_num_count = 0
for num in numbers:
    if num > 0:
        positive_num_count +=1
print ("Final count of +ve no:", positive_num_count)