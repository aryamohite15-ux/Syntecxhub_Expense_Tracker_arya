from database import *
from reports import *
from charts import *

create_file()

while True:

    print("\n========== Expense Tracker ==========")
    print("1. Add Record")
    print("2. View Records")
    print("3. Monthly Summary")
    print("4. Export Excel")
    print("5. Generate Chart")
    print("6. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":

        date = input("Date (YYYY-MM-DD): ")
        entry_type = input("Income/Expense: ").capitalize()
        category = input("Category: ")
        amount = float(input("Amount: "))

        add_record(date, entry_type, category, amount)

        print("Record Added Successfully")

    elif choice == "2":

        records = read_records()

        for row in records:
            print(row)

    elif choice == "3":

        monthly_summary()

    elif choice == "4":

        export_excel()

    elif choice == "5":

        create_chart()

    elif choice == "6":

        print("Thank You!")
        break

    else:
        print("Invalid Choice")