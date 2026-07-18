import pandas as pd

FILE = "expenses.csv"

def monthly_summary():

    df = pd.read_csv(FILE)

    if df.empty:
        print("No Records Found")
        return

    df["Date"] = pd.to_datetime(df["Date"])

    month = input("Enter Month (YYYY-MM): ")

    data = df[df["Date"].dt.strftime("%Y-%m") == month]

    if data.empty:
        print("No Records Found")
        return

    income = data[data["Type"] == "Income"]["Amount"].sum()
    expense = data[data["Type"] == "Expense"]["Amount"].sum()

    print("\n------ Monthly Summary ------")
    print("Income :", income)
    print("Expense:", expense)
    print("Balance:", income - expense)

def export_excel():

    df = pd.read_csv(FILE)

    df.to_excel("summary.xlsx", index=False)

    print("Excel Exported Successfully")