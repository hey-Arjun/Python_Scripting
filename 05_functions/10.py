# Recursive Function
#create a recursive function to calculate a factorial of a number

def factorial(num):
    if num == 0:
        return 1
    else:
        return num * factorial(num - 1)

print(factorial(5))  
