# year is leap year or not
year  = int(input("Enter the year yoou want to check:"))

if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0) : 
    print("leap year")
else:
    print(" not leap year")