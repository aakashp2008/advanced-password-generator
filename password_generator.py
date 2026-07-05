import random
import string

print("🔐 Advanced Password Generator")

# user input
length = int(input("Enter password length: "))

# character sets
letters = string.ascii_letters
digits = string.digits
symbols = string.punctuation

# combine all
all_chars = letters + digits + symbols

# generate password
password = ""

for i in range(length):
    password += random.choice(all_chars)

print("Generated Password:", password)

# strength checker
if length < 6:
    print("Strength: Weak")
elif length < 10:
    print("Strength: Medium")
else:
    print("Strength: Strong")
