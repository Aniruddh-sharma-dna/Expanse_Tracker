import datetime
import time

print(" Expense Tracker")
time.sleep(0.5)

name = input("Enter Your Name: ")
gender = input("Enter Your Gender: ")

if gender.lower() == "male":
    print(f'Hi, Mr. {name}, Expense Tracker Welcomes You')
else:
    print(f'Hi, Ms. {name}, Expense Tracker Welcomes You')

time.sleep(0.5)

expenses = []


def add_expense():
    amount = float(input("Enter the amount: "))
    category = input("Enter your category: ")
    note = input("Enter your note: ")

    expense = {
        "date": datetime.date.today().isoformat(),
        "amount": amount,
        "category": category,
        "note": note
    }

    expenses.append(expense)
    print("✅ Expense Added Successfully")
    time.sleep(0.5)


def view_expenses():
    if not expenses:
        print("No Expenses Found")
        return

    for i, e in enumerate(expenses, start=1):
        print(f"{i}. {e['date']} | ₹{e['amount']} | {e['category']} | {e['note']}")
        time.sleep(0.5)


def total_expenses():
    total = sum(e['amount'] for e in expenses)
    print(f"💰 Total Expenses: ₹{total}")
    time.sleep(0.5)


def filter_by_category():
    cat = input("Enter the category to filter by: ")

    found = False
    for e in expenses:
        if e['category'].lower() == cat.lower():
            print(e)
            found = True
            time.sleep(0.5)

    if not found:
        print("No matching expenses.")


def save_data():
    with open("expenses.txt", "w") as f:
        for e in expenses:
            line = f"{e['date']},{e['amount']},{e['category']},{e['note']}\n"
            f.write(line)

    print("💾 Saved successfully!")
    time.sleep(0.5)


def load_data():
    try:
        with open("expenses.txt", "r") as f:
            for line in f:
                date, amount, category, note = line.strip().split(",")

                expenses.append({
                    "date": date,
                    "amount": float(amount),
                    "category": category,
                    "note": note
                })

        print("📂 Loaded expenses!")
        time.sleep(0.3)

    except FileNotFoundError:
        print("No saved file found.")


# Menu System
while True:
    print("\n--- MENU ---")
    time.sleep(0.2)
    print("1. ADD EXPENSE")
    time.sleep(0.2)
    print("2. VIEW EXPENSES")
    time.sleep(0.2)
    print("3. TOTAL EXPENSES")
    time.sleep(0.2)
    print("4. FILTER BY CATEGORY")
    time.sleep(0.2)
    print("5. SAVE DATA")
    time.sleep(0.2)
    print("6. LOAD DATA")
    time.sleep(0.2)
    print("7. EXIT")
    time.sleep(0.2)

    choice = input("Enter Your Choice: ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        total_expenses()

    elif choice == "4":
        filter_by_category()

    elif choice == "5":
        save_data()

    
