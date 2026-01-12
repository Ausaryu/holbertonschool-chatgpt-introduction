#!/usr/bin/python3

class Checkbook:
    """
    Represents a simple checkbook account.

    Allows the user to deposit money, withdraw money,
    and check the current balance.
    """

    def __init__(self):
        """
        Initializes the checkbook with a balance of 0.0.
        """
        self.balance = 0.0

    def deposit(self, amount):
        """
        Deposits money into the account.

        Parameters:
        amount (float): The amount of money to deposit.

        Returns:
        None
        """
        self.balance += amount
        print("Deposited ${:.2f}".format(amount))
        print("Current Balance: ${:.2f}".format(self.balance))

    def withdraw(self, amount):
        """
        Withdraws money from the account if enough balance is available.

        Parameters:
        amount (float): The amount of money to withdraw.

        Returns:
        None
        """
        if amount > self.balance:
            print("Insufficient funds to complete the withdrawal.")
        else:
            self.balance -= amount
            print("Withdrew ${:.2f}".format(amount))
            print("Current Balance: ${:.2f}".format(self.balance))

    def get_balance(self):
        """
        Displays the current account balance.

        Parameters:
        None

        Returns:
        None
        """
        print("Current Balance: ${:.2f}".format(self.balance))


def read_amount(prompt):
    """
    Prompts the user to enter a valid numeric amount.

    Parameters:
    prompt (str): The message displayed to the user.

    Returns:
    float: A valid numeric amount entered by the user.
    """
    while True:
        user_input = input(prompt).strip()
        try:
            amount = float(user_input)
            return amount
        except ValueError:
            print("Invalid amount. Please enter a numeric value (e.g., 10 or 10.50).")


def main():
    """
    Runs the main program loop and handles user interaction.

    Parameters:
    None

    Returns:
    None
    """
    cb = Checkbook()

    while True:
        action = input(
            "What would you like to do? (deposit, withdraw, balance, exit): "
        ).strip().lower()

        if action == 'exit':
            break
        elif action == 'deposit':
            amount = read_amount("Enter the amount to deposit: $")
            cb.deposit(amount)
        elif action == 'withdraw':
            amount = read_amount("Enter the amount to withdraw: $")
            cb.withdraw(amount)
        elif action == 'balance':
            cb.get_balance()
        else:
            print("Invalid command. Please try again.")


if __name__ == "__main__":
    main()
