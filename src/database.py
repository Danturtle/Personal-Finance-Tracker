import sqlite3
from enum import Enum

class TransactionType(Enum):
    INCOME = "Income"
    EXPENSE = "Expense"

class Category(Enum):
    FOOD = "Food"
    TRANSPORT = "Transport"
    ENTERTAINMENT = "Entertainment"
    CLOTHES = "Clothes"
    OTHER = "Other"

def create_connection():
    connection = sqlite3.connect("data/finance.db")
    return connection    

def create_database():
    with create_connection() as connection:
        cursor = connection.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS transactions (
            tr_id INTEGER PRIMARY KEY AUTOINCREMENT,
            type TEXT NOT NULL
            CHECK(type IN ('Income', 'Expense')),
            date TEXT NOT NULL
            CHECK(date(date) IS NOT NULL),
            category TEXT NOT NULL
            CHECK(category IN ('Food', 'Transport', 'Entertainment', 'Clothes', 'Other', 'Salary')),
            amount REAL NOT NULL
            CHECK(amount > 0),
            description TEXT
            )
        """)
        connection.commit()

def add_transaction(type, date, category, amount, description=""):
    with create_connection() as connection:
        cursor = connection.cursor()
        cursor.execute("""
        INSERT INTO transactions (type, date, category, amount, description)
        VALUES(?, ?, ?, ?, ?)
        """, (type, date, category, amount, description))
        connection.commit()