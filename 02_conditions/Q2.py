#  Movie ticket Booking
# movie tickets are priced on age  $12 for adults (18 and 0ver), $8  for childrn .Everyone gets $2 discount on Wednesday
age  = 22
day  = "Wednesday"
price  = 12 if age >= 18 else 8

if day == "Wednesday":
    price -= 2

print("Ticket price for you is  $",price)