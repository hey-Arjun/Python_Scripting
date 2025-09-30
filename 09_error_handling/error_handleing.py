file = open('youtube.txt', 'w')

try:
    file.write('Hello , welcome')
finally:
    file.close()

    #OR
with open('youtube.txt','w') as file:
    file.write('Hello , welcome')