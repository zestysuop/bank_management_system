class BankAccount:
    def __init__(self, name, acc_no, balance):
        self.name = name
        self.acc_no = acc_no
        self.__balance = balance   # encapsulation (private)

    def deposit(self, amount):
        self.__balance += amount
        print(f"₹{amount} deposited successfully")

    def withdraw(self, amount):
        if amount > self.__balance:
            print("Insufficient balance")
        else:
            self.__balance -= amount
            print(f"₹{amount} withdrawn successfully")

    def check_balance(self):
        print(f"Current Balance: ₹{self.__balance}")

    def display_details(self):
        print("\n--- Account Details ---")
        print("Name:", self.name)
        print("Account No:", self.acc_no)
        self.check_balance()


# Main Program
acc1 = BankAccount("Aqsa", 12345, 5000)

while True:
    print("\n==== BANK MENU ====")
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Check Balance")
    print("4. Display Details")
    print("5. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        amt = int(input("Enter amount: "))
        acc1.deposit(amt)

    elif choice == 2:
        amt = int(input("Enter amount: "))
        acc1.withdraw(amt)

    elif choice == 3:
        acc1.check_balance()

    elif choice == 4:
        acc1.display_details()

    elif choice == 5:
        print("Thank you!")
        break

    else:
        print("Invalid choice")