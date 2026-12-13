import random
import string
password={}
try:
    with open("password.txt","r") as f:
        for line in f:
            wbt,pwd=line.strip().split(":")#remove space and split the line into key and value
            password[wbt]=pwd
except FileNotFoundError:
    pass
def generate_password():
    chars=string.ascii_letters + string.digits + string.punctuation
    password = "".join(random.choice(chars) for i in range(8))
    return password
while True:
    print("\n--------------------PASSWORD GENERATOR SECURE--------------------")
    print("1. SAVE PASSWORD")
    print("2. view PASSWORD")
    print("3. GENERATE PASSWORD")
    print("4. UPDATE PASSWORD")
    print("5. DELETE PASSWORD")
    print("6. EXIT")
    choice=input("Enter your choice: ")
    if choice=="1":
        wbt=input("enter website name: ")
        pwd=input("enter password: ")
        password[wbt]=pwd
        with open("password.txt","w")as f:
            
                f.write(f"{wbt}:{pwd}\n")
        print("saved successfully")
    elif choice=="2":
         if not password:
            print("No passwords saved yet.")
         else:
            for wbt, pwd in password.items():
                print(f"\n{wbt}: {pwd}")
    elif choice=="3":
        print("Generated password:", generate_password())
    elif choice=="4":
        wbt=input("enter website name to update password:")
        if wbt in password:
            pwd=input("enter new password:")
            password[wbt]=pwd
            with open("password.txt","w")as f:
                for wbt, pwd in password.items():
                    f.write(f"{wbt}:{pwd}\n")
        else:
            print("website not found")
    elif choice=="5":
        wbt=input("enter website name to delete password:")
        if wbt in password:
            del password[wbt]
            with open("password.txt","w")as f:
                for wbt, pwd in password.items():
                    f.write(f"{wbt}:{pwd}\n")
            print("deleted successfully")
        else:
            print("website not found")
    elif choice=="5":
        wbt=input("enter website name to delete password:")
        if wbt in password:
            del password[wbt]
            
            print("deleted successfully")
        else:
            print("website not found")
    elif choice=="6":
        break
    else:
        print("Invalid choice.input")        