import streamlit as st
import pandas as pd
from datetime import date
from src.database import create_database, add_transaction, create_connection, TransactionType, Category
from src.analyze import all_transaction

st.set_page_config(page_title="Finance Tracker", layout="wide")

create_database()

st.title("Personal Finance Tracker")
st.markdown("Track your income and expenses easily!")

tab1, tab2 = st.tabs(["Add Transaction", "View Report"])

with tab1:
    st.header("Add a New Transaction")
    
    with st.form("transaction_form", clear_on_submit=True):
        col1, col2 = st.columns(2)
        
        with col1:
            trans_date = st.date_input("Date", date.today())
            trans_type = st.selectbox(
                "Type", 
                options=[t.value for t in TransactionType]
            )
            
        with col2:
            trans_category = st.selectbox(
                "Category", 
                options=[c.value for c in Category]
            )
            trans_amount = st.number_input("Amount ($)", min_value=0.01, step=10.0)
            
        trans_desc = st.text_input("Description (Optional)")
        
        submitted = st.form_submit_button("Save Transaction")
        
        if submitted:
            date_str = trans_date.strftime("%Y-%m-%d")
            final_category = "Salary" if trans_type == "Income" else trans_category
            
            try:
                add_transaction(
                    type=trans_type,
                    date=date_str,
                    category=final_category,
                    amount=trans_amount,
                    description=trans_desc
                )
                st.success("Transaction added successfully!")
            except Exception as e:
                st.error(f"Error: {e}")

with tab2:
    st.header("Financial Summary")
    
    df = all_transaction()
    
    if df.empty:
        st.info("No transactions found. Add some first!")
    else:
        total_income = df[df["type"] == TransactionType.INCOME.value]['amount'].sum()
        total_expense = df[df["type"] == TransactionType.EXPENSE.value]['amount'].sum()
        balance = total_income - total_expense
        
        col1, col2, col3 = st.columns(3)
        col1.metric("Total Income", f"${total_income:,.2f}")
        col2.metric("Total Expense", f"${total_expense:,.2f}", delta=f"-${total_expense:,.2f}" if total_expense > 0 else None)
        col3.metric("Balance", f"${balance:,.2f}", delta=f"{balance:,.2f}")
        
        st.divider()
        
        st.subheader("All Transactions")
        st.dataframe(df, use_container_width=True)
        
        st.subheader("Expenses by Category")
        expense_df = df[df["type"] == TransactionType.EXPENSE.value]
        
        if not expense_df.empty:
            chart_data = expense_df.groupby('category')['amount'].sum()
            st.bar_chart(chart_data)
        else:
            st.write("No expenses to show.")