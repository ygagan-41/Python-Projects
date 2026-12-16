import random

top_of_range = input("type a number: ")

if top_of_range.isdigit():
    top_of_range = int(top_of_range) #type_casting 

    if top_of_range <= 0:
        print("please type a number larger than 0 next time.")
        quit()
else:
    print("please type a number next time")
    quit()

random_number = random.randint(0,top_of_range)
guesses = 0

while True:
    guesses += 1
    user = input("make a guess: ")
    if user.isdigit():
        user = int(user) #type_casting 

    else:
        print("please type a number next time")
        continue
    if user == random_number:
        print("you got it")
        break
    elif user > random_number:
        print("You were above the number!")
    else:
        print("You were below the number!")
        
print("you got it in " , guesses , "guesses")