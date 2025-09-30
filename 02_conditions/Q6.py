# Transeportation

distance = int(input("Enter the Distance in kms : "))

if distance <= 3 : 
    transeport = "walk"
elif distance > 3 and distance < 15 :
    transeport = "Bike"
else:
    transeport = "car"

print("you should take:",transeport )