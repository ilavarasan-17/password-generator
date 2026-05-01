import string
import random


characters = string.ascii_letters + string.digits + string.punctuation

while True:
    length = int(input("Enter password length:"))

    password = ""

    for i in range(length):
        picked = random.choice(characters)
        password = password + picked 

    print("your password:",password)

    save = input("Save this password? (yes/no): ")
    if save == "yes":
        file = open("password.txt","a")
        file.write(password + "\n")
        file.close()
        print("password saved to passwords.txt ")
    
    while True:
        again = input("generate again ? (yes/no):")
        if again == "yes" or again == "no":
            break
        else:
            print("please type yes or no only!")

    if again == "no":
        print("Goodbye!")
        break
