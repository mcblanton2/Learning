from time import sleep
"""with open("users.txt", "w") as file:
    file.write("Madison,Password123\n")
    file.write("Alaina,Bird101\n")
    file.write("Trae,Apple1\n") """


def login():
    print("----Login Page------")

    username_input = input("Enter Username: ")
    password_input = input("Enter Password:")

    
    login_Success = False

    with open("users.txt", "r") as file:
        for line in file:
            username, password = line.strip().split(",")

            if username_input == username and password_input == password:
                login_Success = True
                break

    if login_Success:
        print("Login succesfull!")
        print(f"Welcome, {username_input}")
        return True
    else:
        print("Login Failed")
        print("Returning to main menu")
        return False
    
def signup():
    print("\n----Signup Menu-----\n")
    
    username = input("Create username:")
    password = input("Create password:")


    with open("users.txt", "a") as file:
              file.write(f"{username},{password}\n")

    print("Account created successfully!")
    print("returning to Main Menu\n")


balance = 0.00
def account_menu():
     global balance

     while True:
          print("----Account Menu----")
          print("1. Check Balance")
          print("2. Deposit Money")
          print("3. Withdraw Money")
          print("4. Exit Program")

          choice = input("Please make your selection:")

          if choice.lower() == "check balance" or choice == "1":
               sleep(1)
               print(f"Your balance stands at: ${balance:0.2f}")

          elif choice.lower() == "deposit money" or choice == "2":
               amount = float(input("Please enter an amount to deposit: $"))
               if amount > 0:
                balance += amount
                sleep(1)
                print(f"{amount:0.2f} has been deposited, new balance of: ${balance:0.2f}")
               else:
                    print("The amound must be greater than 0")

          elif choice.lower() == "withdraw money" or choice == "3":
               amount = float(input("Please enter an amount to withdraw: $"))
               if amount > 0 and amount <= balance:
                    balance -= amount
                    sleep(1)
                    print(f"{amount:0.2f} has been withdrawn, new balance of: ${balance:0.2f}")
               else:
                    print("The amount can't be zero or more than what you currently hold as a balance." \
                    "\nBalance: ${balance:0.2f}")
          elif choice.lower() == "exit program" or choice == "4":
               print("Exiting account menu")
               sleep(3)
               break
          else:
               print("I am sorry, could you try the input again? That wasn't recognized." \
               "\nTry: 1, 2, 3, 4.")

while True:
    print("----Main Menu----")
    print("1. Login")
    print("2. Signup")
    print("3. Quit")

    choice = input("Type what you would like to do(Login, signup, Quit):")

    if choice.lower() == "login" or choice == "1":
         logged_in = login()

         if logged_in:
            account_menu()
              
         
    elif choice.lower() == "signup" or choice == "2":
         signup()

    elif choice.lower() == "quit" or choice.lower() == "q" or choice == "3":
         print("Goodbye")
         sleep(3)
         break
    
    else:
         print("invalid choice, please type login, signup, or quit")







     