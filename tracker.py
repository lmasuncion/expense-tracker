# Project: Expense Tracker | Installment 6
# Author : Luis Miguel A. Asuncion
# Expense Tracker for your expenses

def print_banner():
    """Print the program banner"""
print("=" * 40)
print("\tEXPENSE TRACKER")
print("\tTrack your everyday expenses")
print("=" * 40)

def print_menu():
    """Print the main menu"""
    print("\nMAIN MENU")
    print("\t[1] Add an expenses")
    print("\t[2] View all expenses")
    print("\t[3] Show total spent")
    print("\t[4] Exit")

def print_footer(name):
    """Print goodbye message and footer"""
    print(f"Goodbye, {name}!")
    print("-" * 48)
    print("Made by: Luis Miguel A. Asuncion | Installment 6")
    print("=" * 48)

def calculate_tax(subtotal, tax_percent):
    """Return tax for subtotal"""
    return subtotal * tax_percent / 100

def size_message(amount):
    """Return size message for an amount"""
    if amount > 200:
                return "  Huge expense - are you sure?"
    elif amount > 100:
                return "  Big expense."
    elif amount > 50:
                return "  Moderate expense."
    else:
                return "  Small expense."

def add_expense(expenses):
     """Ask for one expense and append it to the list"""
     item = input("Item? ")
     amount = float(input("Amount? "))
     category = input("Category? ")
     expenses.append({"item": item, "amount": amount, "category": category})
     print(size_message(amount))

def show_expenses(expenses):
     """Print every expense in number"""
     if len(expenses) == 0:
          print(" No expenses yet.")
     else:
          number = 1
          for expense in expenses:
               print(f" {number}. {expense['item']} ({expense['category']}):\t${expense['amount']}")

def show_total(expenses, tax_percent, budget):
     """Print the count, totals, and budget verdict"""
     count = len(expenses)
     subtotal = 0
     for expense in expenses:
          subtotal += expense['amount']
     tax = calculate_tax(subtotal, tax_percent)
     total = subtotal + tax
     over_budget = total > budget
     left = budget - total
     print(f" Expenses:\t{count}")
     print(f" Subtotal:\t{subtotal}")
     print(f" Tax ({tax_percent}%):\t${tax}")
     print(f" Grand total:\t{total}")           
     if over_budget:
          print(f" Over budget by ${total - budget}!")     
     elif total > budget * 0.9:
          print(f" Careful: only ${left} left.")
     else:
          print(f" Within budget. ${left} left.")

def main():
    """Run the whole expense tracker."""
    expenses = []
    print_banner()
    name = input("What's your name? ")
    tax_percent = float(input("Tax rate %? "))
    budget = float(input("Your budget? "))
    print(f"Welcome, {name}!")

    choice = ""
    while choice != "4":
        print_menu()
        choice = input("Choose 1-4: ")
        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            show_expenses(expenses)
        elif choice == "3":
            show_total(expenses, tax_percent, budget)
        elif choice == "4":
            print_footer(name)
        else:
            print("  Please choose 1, 2, 3 or 4.")


main()

