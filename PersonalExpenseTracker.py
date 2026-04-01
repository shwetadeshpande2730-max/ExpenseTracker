import csv
import os

expenseArray = []
monthlyBudget = 0.0
script_dir = os.path.dirname(os.path.abspath(__file__))


def Menu():
    try:
        while True:
            print('\nSelect Option')
            i = int(input(
                '1. Add Expense \n2. View Expense \n3. Track Budget \n4. Save Expense \n5. Exit\n'))

            if i == 1:
                expense()
            elif i == 2:
                view()
            elif i == 3:
                track()
            elif i == 4:
                save()
            elif i == 5:
                print("Exiting...")
                break
            else:
                print("Invalid choice")
    except ValueError:
        print("Please enter a valid number.")


def expense():
    expDate = input("Enter Expese Date (DD/MM/YYYY) : ")
    category = input("Enter Category : ")
    try:
        amount = float(input("Enter Amount : "))
    except ValueError:
        print("Please enter a valid amount.")
        return
    description = input("Enter Description : ")
    global expenseArray
    expenseArray.append({
        "Date": expDate,
        "Category": category,
        "Amount": amount,
        "Description": description
    })


def setBudget():
    global monthlyBudget
    monthlyBudget = float(input("Enter Monthly Budget : "))
    print(f"Monthly Budget set to: {monthlyBudget}")


def view():
    print("\n--- Expense List ---")
    print("\nDate\t\tCategory\t\tAmount\t\tDescription")
    print("----------------------------------------------------------------------")
    for exp in expenseArray:
        print(
            f"{exp['Date']}\t{exp['Category']}\t\t{exp['Amount']}\t\t{exp['Description']}")


def track():
    if (monthlyBudget == 0):
        print("Please set your monthly budget first.")
        setBudget()
    totalExpense = float(sum(exp['Amount'] for exp in expenseArray))
    if totalExpense > monthlyBudget:
        print("You have exceeded your monthly budget!")
        print(f"Total Expense: {totalExpense}, Budget: {monthlyBudget}")
    else:
        print(f"You have {monthlyBudget-totalExpense} left for the month")


def save():
    file_path = os.path.join(script_dir, "expenses.csv")
    with open(file_path, "w", newline='', encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["Date", "Category", "Amount", "Description"])

        for exp in expenseArray:
            writer.writerow([exp['Date'], exp['Category'],
                             exp['Amount'], exp['Description']])

    print("Expenses saved to expenses.csv")


def load():
    global expenseArray
    try:
        file_path = os.path.join(script_dir, "expenses.csv")
        with open(file_path, "r", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            expenseArray = []
            for row in reader:
                expenseArray.append({
                    "Date": row["Date"],
                    "Category": row["Category"],
                    "Amount": float(row["Amount"]),
                    "Description": row["Description"]
                })
        print("Expenses loaded successfully")
    except FileNotFoundError:
        print("No saved expenses found.")


load()
Menu()
