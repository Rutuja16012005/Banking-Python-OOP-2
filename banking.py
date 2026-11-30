from abc import ABC, abstractmethod
from datetime import datetime
#custom exceptions
class InsufficientBalanceError(Exception):
    pass

class AccountNotFoundError(Exception):
    pass

class CustomerNotFoundError(Exception):
    pass

#customer class
class Customer:
    def __init__(self, customer_id, name, phone, email):
        self.customer_id = customer_id
        self.name = name
        self.phone = phone
        self.email = email
        self.accounts = []

    def display_customer(self):
        print("\n-----Customer Details-----")
        print("Customer ID :", self.customer_id)
        print("Name :", self.name)
        print("Phone :", self.phone)
        print("Email :", self.email)
        print("Accounts :", self.accounts)

#account class
class Account(ABC):
    def __init__(self, account_number, customer_id):
        self.account_number = account_number
        self.customer_id = customer_id
        self.balance = 0
        self.transactions = []

    @abstractmethod
    def account_type(self):
        pass

    def deposit(self, amount):

        if amount <= 0:
            print("Amount must be greater than 0")
            return
        
        self.balance += amount

        self.transactions.append(
            (
                "Deposit",
                amount,
                datetime.now()
            )
        )

        print("Deposit successful!")
        print("Current Balance: ₹", self.balance)

    def withdraw(self, amount):

        if amount <= 0:
             print("Amount must be greater than 0")
             return
        
        if amount > self.balance:
            raise InsufficientBalanceError("Insufficient Balance!")
        
        self.balance -= amount

        self.transactions.append(
            (
                "Withdrwa",
                amount,
                self.balance,
                datetime.now()
            )
        )

        print("Withdrawl successful!")
        print("Current Balance: ₹", self.balance)

#savings account
class SavingsAccount(Account):
    def account_type(self):
        return  "Savings Account"
    
#current account
class CurrentAccount(Account):
    def account_type(self):
        return "Current Account"
    
#bank class
class Bank:
    def __init__(self):

        self.customer = {}
        
        self.account = {}

        self.customer_number = 1
        self.savings_number = 1001
        self.current_number = 1001

    #register customers
    def register_customer(self):

            name = input("Enter customer name: ")
            phone = input("Enter phone: ")
            email = input("Enter email: ")

            customer_id = "C" + str(
                self.customer_number
            ).zfill(3)

            customer = Customer(
                customer_id,
                name,
                phone,
                email
            )

            self.customer[customer_id] = customer

            self.customer_number += 1

            print("\nCustomer registered successfully!")
            print("Customer ID:", customer_id)

    #create account
    def create_account(self):

                customer_id = input("Enter Customer ID: ")
                #print("DEBUG:", self.customer)

                if customer_id not in self.customer:
                    raise CustomerNotFoundError("Customer not found!")
                
                print("\n1. Savings Account")
                print("2. Current Account")
                
                choice = int(input("Choose account type: "))

                if choice == 1:

                            account_number = (
                                 "SAV" +
                                 str(self.savings_number)
                            )

                            account = SavingsAccount (
                                  account_number,
                                  customer_id
                            )

                            self.savings_number += 1

                elif choice == 2:

                            account_number = (
                                 "CUR" +
                                  str(self.current_number)
                             )

                            account = CurrentAccount(
                                account_number,
                                customer_id
                            )

                            self.current_number += 1

                else:
                            print("Invalid account type!")
                            return
                
                self.account[account_number] = account

                print("DEBUG ACCOUNTS:", self.account.keys())

                self.customer[
                    customer_id
                ].accounts.append(account_number)

                print("\nAccount created successfully!")
                
                print("Account Number:", account_number)

    #find account
    def find_account(self, account_number):
                print("Searching:", account_number)
                print("Available:", self.account.keys())

                if account_number not in self.account:
                    raise AccountNotFoundError("Account not found!")
                
                return self.account[account_number]
            
    #deposit
    def deposit_money(self):
                account_number = input("Enter account number:")
                
                amount = float(input("Enter amount:₹"))

                account = self.find_account(account_number)

                account.deposit(amount)

    #withdraw
    def withdraw_money(self):

                account_number = input("Enter account number:")

                amount = float(input("Enter amount:₹"))

                account = self.find_account(account_number)

                account.withdraw(amount)

    #transfer
    def transfer_money(self):
                
                print("DEBUG:", self.account)

                from_account = input("From Account:").strip().upper()

                to_account = input("To Account:").strip().upper()

                print("DEBUG ACCOUNTS:", self.account.keys())
                print("DEBUG FROM:", from_account)
                print("DEBUG TO:", to_account)

                amount = float(input("Amount:₹"))

                sender = self.find_account(from_account)

                receiver = self.find_account(to_account)
                

                if amount > sender.balance:
                    raise InsufficientBalanceError("Insufficient balance!")
                
                sender.balance -= amount
                receiver.balance += amount

                

                sender.transactions.append(
                    (
                        "Transfer Sent",
                        amount,
                        sender.balance,
                        datetime.now()
                    )
                )

                receiver.transactions.append(
                    (
                        "Transfer Received",
                        amount,
                        receiver.balance,
                        datetime.now()
                    )
                )

                print("\nTransfer successful!")

    #check balance
    def check_balance(self):

                account_number = input("Enter account number:")

                account = self.find_account(account_number)

                print("Current Balance:₹",account.balance)

    #account details
    def account_details(self):

                account_number = input("Enter account number:")

                account = self.find_account(account_number)

                print("\n-----Account Details-----")
                print("Account Number:",account.account_number)
                print("Customer ID:",account.customer_id)
                print("Account Type:",account.account_type())
                print("Balance:₹",account.balance)

    #transaction history
    def transaction_history(self):

                account_number = input("Enter account number:")

                account = self.find_account(account_number)

                print("\n---Transaction History---")

                if len(account.transactions) == 0:
                    
                    print("No transactions found.")

                    return
                
                for transaction in account.transactions:

                 print(
                    transaction[3],
                    "|",
                    transaction[0],
                    "|₹",
                    transaction[1],
                    "|Balance:",
                    transaction[2]
                )

    #search customer
    def search_customer(self):

                keyword = input("Enter Customer ID or Name:")

                found = False

                for customer in self.customers.values():

                    if (customer.customer_id == keyword or customer.name.lower() == keyword.lower()):

                      customer.display_customer()
                      found = True
           
                if not found:
                      raise CustomerNotFoundError("Customer not found!")
    #close account
    def close_account(self):

            account_number = input("Enter account number:")

            account = self.find_account(account_number)
            
            if account.balance != 0:

                print("Cannot close account.")

                print("First withdraw all money.")

                return
            
            del self.accounts[account_number]

            print("Account closed successfully!")

#main program
bank = Bank()

while True:

    print("\n")
    print("=" * 40)
    print("BANKING MANAGEMENT SYSTEM")
    print("=" * 40)

    print("1. Register Customer")
    print("2. Create Account")
    print("3. Deposit Money")
    print("4. Withdraw Money")
    print("5. Transfer Money")
    print("6. Check Balance")
    print("7. View Account Details")
    print("8. Transaction History")
    print("9. Search Customer")
    print("10. Close Account")
    print("11. Exit")


    try:

        choice = int(input("\nEnter your choice:"))

        if choice == 1:
            bank.register_customer()
        elif choice == 2:
            bank.create_account()
        elif choice == 3:
            bank.deposit_money()
        elif choice == 4:
            bank.withdraw_money()
        elif choice == 5:
            bank.transfer_money()
        elif choice == 6:
            bank.check_balance()
        elif choice == 7:
            bank.account_details()
        elif choice == 8:
            bank.transaction_history()
        elif choice == 9:
            bank.search_customer()
        elif choice == 10:
            bank.close_account()
        elif choice == 11:
            print("\nThank you for using" "Banking Management System!")

            break
        else:
            print("Invalid choice!")

    except (
        InsufficientBalanceError,
        AccountNotFoundError,
        CustomerNotFoundError
    ) as e:
        print("\nError:",e)
    
    except ValueError:
        print("\nPlease enter valid input!")

