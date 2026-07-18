import pandas as pd
import matplotlib.pyplot as plt

FILE = "expenses.csv"

def create_chart():

    df = pd.read_csv(FILE)

    if df.empty:
        print("No Records")
        return

    income = df[df["Type"]=="Income"]["Amount"].sum()
    expense = df[df["Type"]=="Expense"]["Amount"].sum()

    plt.bar(["Income","Expense"],[income,expense])

    plt.title("Income vs Expense")
    plt.ylabel("Amount")

    plt.savefig("monthly_chart.png")

    plt.show()

    print("Chart Saved")