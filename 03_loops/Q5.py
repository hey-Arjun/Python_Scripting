#  first non repetitive char 
character = str(input("Enter the string:"))

for char in character:
    print(char)
    if character.count(char) == 1:
        print("char is :" ,char)
        break