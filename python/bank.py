class BankingSystem:
    def __init__(self):
        self.username = ""
        self.password = ""
        self.balance = 0
        self.created = False
        self.logged_in = False


    def create_account(self):
        if self.created:
            print("Account already exists!")
            return

        print("\n----- CREATE ACCOUNT -----")
        self.username = input("Enter username: ")
        self.password = input("Enter password: ")
        self.balance = 500
        self.created = True

        print("Account created successfully!")
        print("Initial deposit: Rs. 500")

    def login(self):
        if not self.created:
            print("Please create an account first!")
            return

        print("\n----- LOGIN -----")

        name = input("Enter username: ")
        password = input("Enter password: ")

        if self.username == name and self.password == password:
            print("Login successful!")
            self.logged_in = True
            self.menu()
        else:
            print("Invalid username or password!")

    def deposit(self):
        amount = float(input("Enter deposit amount: Rs. "))

        if amount <= 0:
            print("Deposit amount must be greater than zero!")
        else:
            self.balance = self.balance + amount
            print("Amount deposited successfully!")
            print("Current balance: Rs.", self.balance)

    def withdraw(self):
        amount = float(input("Enter withdrawal amount: Rs. "))

        if amount <= 0:
            print("Enter a valid amount!")
        elif self.balance - amount < 200:
            print("Minimum Rs. 200 must be maintained!")
        else:
            self.balance = self.balance - amount
            print("Withdrawal successful!")
            print("Current balance: Rs.", self.balance)

    def check_balance(self):
        print("Your current balance is Rs.", self.balance)

    def menu(self):
        while self.logged_in:
            print("\n----- BANKING MENU -----")
            print("1. Deposit")
            print("2. Withdraw")
            print("3. Check Balance")
            print("4. Logout")

            choice = input("Enter your choice: ")

            if choice == "1":
                self.deposit()

            elif choice == "2":
                self.withdraw()

            elif choice == "3":
                self.check_balance()

            elif choice == "4":
                self.logged_in = False
                print("Logged out successfully!")

            else:
                print("Invalid choice! Try again.")

bank = BankingSystem()

while True:
    print("\n===== WELCOME TO BANK =====")
    print("1. Create Account")
    print("2. Login")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        bank.create_account()

    elif choice == "2":
        bank.login()

    elif choice == "3":
        print("Thank you for using our bank!")
        break

    else:
        print("Invalid choice!")