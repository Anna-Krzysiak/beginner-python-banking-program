# Python Banking Program

# Displays the user's current account balance
def showbalance(balance):
    print("**************************")
    print(f"Your balance is ${balance:.2f}")
    print("**************************")


# Prompts the user for a deposit amount and returns the amount
def deposit():
    print("**************************")
    amount = float(input("Please enter an amount to be deposited: "))
    print("**************************")

    # Prevents negative amounts from being deposited
    if amount < 0:
        print("**************************")
        print("That is not a valid amount")
        print("**************************")
        return 0  # Return 0 so the balance is not changed
    else:
        return amount


# Prompts the user for a withdrawal amount and returns the amount
def withdraw(balance):
    print("**************************")
    amount = float(input("Please enter the amount to be withdrawn: "))
    print("**************************")

    # Prevents the user from withdrawing more money than they have
    if amount > balance:
        print("**************************")
        print("Insufficient funds")
        print("**************************")
        return 0

    # Prevents negative withdrawal amounts
    elif amount < 0:
        print("**************************")
        print("Amount must be greater than 0")
        print("**************************")
        return 0

    else:
        return amount


# Contains the main logic of the banking program
def main():
    balance = 0
    is_running = True

    # Continue displaying the menu until the user chooses to exit
    while is_running:
        print("**************************")
        print("   Banking Program   ")
        print("**************************")
        print("1. Show Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Exit")

        print("**************************")
        choice = input("Please enter your choice (1-4): ")
        print("**************************")

        # Display the current balance
        if choice == '1':
            showbalance(balance)

        # Add the deposited amount to the balance
        elif choice == '2':
            balance += deposit()

        # Subtract the withdrawn amount from the balance
        elif choice == '3':
            balance -= withdraw(balance)

        # Stop the program
        elif choice == '4':
            is_running = False

        # Handle invalid menu choices
        else:
            print("**************************")
            print("That is not a valid choice")
            print("**************************")

    # Display a message when the program ends
    print("***************************")
    print("Thank you! Have a nice day!")
    print("**************************")


# Runs main() only when this file is executed directly
# This also allows the file to be imported without automatically running the program
if __name__ == '__main__':
    main()
