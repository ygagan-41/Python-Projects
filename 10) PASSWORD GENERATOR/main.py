import random
import string

def generate_password(min_length, numbers=True,special_characters=True):
    letters = string.ascii_letters
    digits = string.digits
    special = string.punctuation

    characters = letters
    if numbers:
        characters +=digits
    if special_characters:
        characters +=special

    pwd = ""
    meet_citeria = False
    has_number = False
    has_special = False

    while not meet_citeria :
       new_char = random.choice(characters)
       pwd += new_char
       
       if new_char in digits:
        has_number = True
       elif new_char in special:
          has_special = True
       meet_citeria = True

       if numbers:
          meet_citeria = has_number
       if special_characters:
          meet_citeria = meet_citeria and has_special
    return pwd

min_length = input("enter the minimum length: ")
has_number = input("do you want to have numbers (y/n) ? ").lower() == "y"
has_special = input("do you want to have special characters(y/n) ? ").lower() == "y"
pwd = generate_password(min_length,has_number, has_special)
print("the generated password is ",pwd)