
# we will use cryptography for encrypt the passwords
from cryptography.fernet import Fernet

'''def write_key():
    key = Fernet.generate_key()
    with open("key.key","wb") as key_file:
        key_file.write(key)'''

def load_key():
    file = open("key.key","rb")
    key = file.read()
    file.close()
    return key

master_pwd = input("what is the master password? ")
key = load_key()
fer = Fernet(key)

def view():
    with open('passwords.txt', 'r') as f:
        for line in f.readlines():
            data = line.rstrip()

            if "|" in data:
                user, passw = data.split("|", 1)

                print("User:", user, "| Password:",
                      fer.decrypt(passw.encode()).decode())

def add():
    name = input('Account Name: ')
    pwd = input("Password: ")

    with open('passwords.txt', 'a') as f:
        f.write(name + "|" + fer.encrypt(pwd.encode()).decode() + "\n")

while True:
    mode = input("would you like to add a new password or view existing ones(view/add/quit)").lower()

    if mode == "quit":
        exit()

    elif mode == "view":
        view()

    elif mode == "add":
        add()

    else:
        print("invalid code")
        continue
