# Personal Finance Tracker

A simple personal finance management application built with Python. It helps users record their income and expenses, monitor their financial balance, and review their spending habits.

The project provides two interfaces: a command-line interface (CLI) and a web-based interface built with Streamlit.

## Features

- **Transaction Management:** Add income and expense transactions.
- **Transaction Categories:** Organize expenses into categories such as Food, Transport, Entertainment, Clothes, and Other.
- **Date Management:** Set a transaction date or use the current date.
- **Financial Summary:** View total income, total expenses, and current balance.
- **Expense Analysis:** Identify the highest expense and the category with the highest total spending.
- **Data Visualization:** Display expenses by category using a bar chart.
- **Data Persistence:** Store transactions in an SQLite database.

## Technologies Used

- **Python** – Core programming language
- **Streamlit** – Web-based user interface
- **SQLite** – Database management
- **Pandas** – Data processing and analysis
- **NumPy** – Numerical calculations

## Project Structure

```text
Personal-Finance-Tracker/
│
├── data/
│   └── finance.db
│
├── src/
│   ├── analyze.py
│   └── database.py
│
├── .gitignore
├── app.py
├── web_app.py
└── README.md
```

## Installation

1. Clone the repository:

```bash
git clone https://github.com/Danturtle/Personal-Finance-Tracker.git
```

2. Navigate to the project directory:

```bash
cd Personal-Finance-Tracker
```

3. Install the required libraries:

```bash
pip install streamlit pandas numpy
```

## How to Run

### Web Interface (Streamlit)

Run the following command:

```bash
streamlit run web_app.py
```

The application will open in your default web browser.

### Command-Line Interface (CLI)

To use the terminal-based version, run:

```bash
python app.py
```

## Database

The application uses SQLite to store transaction records in `data/finance.db`.

The database is created automatically when the application starts, provided that the `data` directory exists.

Each transaction contains:

- Transaction ID
- Type (Income or Expense)
- Date
- Category
- Amount
- Description

## Screenshots

<img width="1917" height="897" alt="Screenshot 2026-12-23 181850" src="https://github.com/user-attachments/assets/84bf1c21-357b-48b0-8543-bd795f6f3b77" />
<img width="1917" height="847" alt="Screenshot 2026-12-23 182021" src="https://github.com/user-attachments/assets/846c84b1-b520-4e51-9dad-6fb3254cea9a" />
<img width="1917" height="902" alt="Screenshot 2026-12-23 182051" src="https://github.com/user-attachments/assets/ed3c0aa9-a1ed-4778-8ddc-8a0dc02e5197" />
<img width="1917" height="898" alt="Screenshot 2026-12-23 182134" src="https://github.com/user-attachments/assets/9502548a-61c6-426a-9c70-776c99358c2c" />


---

**Note:** This project was developed as a personal programming project to practice Python, database management, and data analysis.
