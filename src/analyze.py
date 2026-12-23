import pandas as pd
import numpy as np
from src.database import create_connection, TransactionType, Category

def all_transaction():
    with create_connection() as connection:
        tr_df = pd.read_sql_query("SELECT * FROM transactions", connection)
        return tr_df

def report_transaction():
    rp_df = all_transaction()

    if rp_df.empty:
        return "No transaction!"

    total_income = rp_df[rp_df["type"] == TransactionType.INCOME.value]['amount'].sum()
    total_expense = rp_df[rp_df["type"] == TransactionType.EXPENSE.value]['amount'].sum()

    balance = total_income - total_expense
    if balance < 0:
        status = "WARNING!: You are overspending!"
    else:
        status = "Everything is fine!"

    expenses = rp_df[rp_df["type"] == TransactionType.EXPENSE.value]
    if not expenses.empty:
        max_expense = np.max(expenses['amount'])

        top_category = expenses.groupby('category')['amount'].sum().idxmax()

    else:
        max_expense = 0
        top_category = "No expenses!"

    incomes = rp_df[rp_df["type"] == TransactionType.INCOME.value]
    if not incomes.empty:
        max_income = np.max(incomes['amount'])

    else:
        max_income = 0

    report = f"""
    =========================
    FINANCIAL SUMMARY
    =========================
    Total Income : {total_income:,.2f}$

    Total Expense : {total_expense:,.2f}$

    Max Income : {max_income:,.2f}$

    Max Expense : {max_expense:,.2f}$

    Top Category : {top_category}

    ------------------------
    Balane : {balance:,.2f}$
    {status}
    """

    print(report)
    return report