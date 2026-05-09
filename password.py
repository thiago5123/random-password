import random


caracteres = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
password_length = int(input("introduce la longitud de tu contraseña: "))
password = ""



for i in range(password_length):
    password += random.choice(caracteres)
    
print("tu contraseña es: " + password)
