# determine if fruit is ripe , overripe , unripe based on its colour (eg banana : unripe , yellow - ripe , brown - overripe)
Banana  = str(input("Enter colour of banana:")).lower()

if Banana  not in ["yellow" or "green" or "brown"] :
    print("Invalid")
    exit()

if Banana == "yellow":
    print("ripe")
elif Banana == "green":
    print("unripe")
else:
    Banana = "OverRipe"