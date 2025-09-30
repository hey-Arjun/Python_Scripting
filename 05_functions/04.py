# function returning multiple values  
# create a func that input is radius and i ll tell area and circumference
import math
R = int(input("Enter Radius : "))
def question(R):
    area  =  3.14 * (R ** R)
    circumference = 2* 3.14 * R
    return area , circumference


print("Area & perimetre of circle is : ", question(R))

