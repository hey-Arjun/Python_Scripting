# Reverse a  string 
input_str = str(input("Enter a string:"))
reverse_str = "" 

for char in input_str:
    reverse_str = char + reverse_str 
print(reverse_str)
