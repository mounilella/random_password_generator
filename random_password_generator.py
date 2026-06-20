import random
import string

print("=== Random Password Generator ===")

#Get password length
while True:
    try:
        length = int(input("Enter password length: "))
        if length < 4:
            print("Password length should be atleast 4.")
        else:
            break
    except ValueError:
        print("Please enter a valid number.")

#User choices
use_letters = input("Include letters? (y/n):").lower()
use_numbers = input("Include numbers? (y/n):").lower()
use_symbols = input("Include symbols? (y/n):").lower()

characters = ""

if use_letters == "y":
        characters += string.ascii_letters

    
if use_numbers == "y":
        characters += string.digits

    
if use_symbols == "y":
        characters += string.punctuation

    #Check if atleast one option is selected
if characters == "":
        print("Error: You must select at least one character type.")
else:
        password = ""

        for i in range(length):
            password += random.choice(characters)

        print("\nGenerated Password:")
        print(password)
    