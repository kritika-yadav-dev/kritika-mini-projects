import random

letters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
number = "0123456789"
symbols = "!@#$%^&*()"

all_chars = letters + number + symbols

length = int(input("Enter password length: "))

password = ""

for i in range(length):
    password+= random.choice(all_chars)

print(f"Generated password is: {password}")

