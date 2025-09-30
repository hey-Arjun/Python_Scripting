# print multiplication table for giveno upto 10  but skip fifth iteration

number = 3
for i in range(1,11):
    if i == 5:
        continue
    print(number , 'X' ,  i , '=' , number * i)

 