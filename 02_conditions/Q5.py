# Weather

weather  = str(input("Enter the weather:")).lower()
if weather not in ["sunny" , "Rainy" , "snowy"]:
    print("idk about this shit")
    exit()
if weather  == "sunny":
    print("Go for a walk")
elif weather == "snowy":
    print("Build a snowmen")
else:
    print("Read a book")