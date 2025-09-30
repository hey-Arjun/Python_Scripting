# Validate Input keep asking until no is between 0 to 100

while True:
    number  = int(input("Enter value between 1 to 100: "))
    if 1< number <=100:
        print("Thanks")
        break
    else:
        print("Invalid no Try again")
