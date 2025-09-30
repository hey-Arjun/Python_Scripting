# Grade Calculator
# assign a letter grade based o student score A(90-100) , B(80-89), C(70-79),D(70-79),F

Grade = int(input("Enter marks you got:"))
if Grade >= 101:
    print("Please verify your Grade again")
    exit()

if Grade >= 90:
    print("A")
elif Grade >= 80:
    print("B")
elif Grade >= 70:
    print("C")
elif Grade >= 60:
    print("D")
else:
    print("F")