import random

lowercase = ["a","b","c","d","e","f","g","h","i","j","k","l","m","n","o","p","q","r","s","t","u","v","w","x","y","z"]
uppercase = ["A","B","C","D","E","F","G","H","I","J","K","L","M","N","O","P","Q","R","S","T","U","V","W","X","Y","Z"]
numbers = ["0","1","2","3","4","5","6","7","8","9"]
symbols = ["!","@","#","$","%","^","&","*","(",")","-","_","=","+","[","]","{","}",";","'",'"',",",".","<",">","?","/","|","\\","`","~"]

print("Welcome to the PyPassword Generator")
nr_lowercase = int(input("How many lowercase letters would you like : "))
nr_uppercase = int(input("How many uppercase letters would you like : "))
nr_numbers = int(input("How many numbers would you like : "))
nr_symbols = int(input("How many symbols letters would you like : "))

password_list = []
for char in range(0 , nr_lowercase ):
    password_list.append(random.choice(lowercase))

for char in range(0 , nr_uppercase ):
    password_list.append(random.choice(uppercase))

for char in range(0 , nr_numbers ):
    password_list.append(random.choice(numbers))

for char in range(1 , nr_symbols +1):
    password_list.append(random.choice(symbols))


random.shuffle(password_list)

password = ""
for char in password_list:
    password += char

print(password)

