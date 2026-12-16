print("Welcome to my Quiz! ")

playing = input("Do You Want to Play? ")

if playing.lower() != "yes":
    quit() #terminate the program

print("OKay! Lets Play :)")
score = 0

answer = input("what does cpu stand for? ")
if answer.lower() == "central processing unit":
    print("Correct!")
    score += 1
else:
    print("Incorrect! ")

answer = input("what does psu stand for? ")
if answer.lower() == "power supply unit":
    print("Correct!")
    score += 1
else:
    print("Incorrect! ")

answer = input("what does gpu stand for? ")
if answer.lower() == "graphics processing unit":
    print("Correct!")
    score += 1
else:
    print("Incorrect! ")

answer = input("what does RAM stand for? ")
if answer.lower() == "random access memory":
    print("Correct!")
    score += 1
else:
    print("Incorrect! ")
    
print("you got " + str(score) + " questions correct")
print("You got " + str((score / 4) * 100) + "%.")