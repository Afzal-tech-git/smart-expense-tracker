import streamlit as st
import csv
import os

FILE_NAME = "expenses.csv"
st.set_page_config(page_title="Smart Expense Tracker", page_icon="💰", layout="centered")
st.title("💰 Smart Expense Tracker & Budget Planer")
st.write("Aap business aur zaati khrchon ka hisaab rkhen aur apne budget ko smartly manage karein!")
st.sidebar.header("Add New Expense")
monthly_budget = st.sidebar.number_input("Set Monthly Budget (Rs.)", min_value=0.0, value=5000.0, step=100.0)

def get_total_expenses():
    if not os.path.exists(FILE_NAME):
        return 0.0
    with open(FILE_NAME, mode='r') as file:
        reader = csv.DictReader(file)
        total = sum(float(row['Amount']) for row in reader)
    return total
st.header("Add a New Expense")
with st.form(key='expense_form'):
    date = st.date_input("Date")
    category = st.selectbox("Category", ["Food", "Transport", "Entertainment", "Utilities", "Other"])
    amount = st.number_input("Amount (Rs.)", min_value=0.0, step=10.0)
    description = st.text_input("Description (optional)")
    submit_button = st.form_submit_button(label='Add Expense')
if submit_button:
    with open(FILE_NAME, mode='a', newline='') as file:
        writer = csv.writer(file)
        if file.tell() == 0:
            writer.writerow(["Date", "Category", "Amount", "Description"])
        writer.writerow([date, category, amount, description])
    st.success("Expense added successfully!")
    
st.header("Your Financial Dashboard")
current_total = get_total_expenses()
col1, col2, = st.columns(2)
col1.metric(label="Total Expenses This Month", value=f"Rs. {current_total:.2f}")
col2.metric(label="Remaining Budget", value=f"Rs. {monthly_budget - current_total:.2f}")
if current_total > monthly_budget:
    st.warning("You have exceeded your monthly budget! Consider reviewing your expenses.")
elif current_total > 0.8 * monthly_budget:
    st.info("You are approaching your monthly budget limit. Keep an eye on your spending!")
else:
    st.success("You are within your budget. Great job managing your expenses!")
st.header("All Recorded Expenses")
expenses = []
if os.path.exists(FILE_NAME):
    with open(FILE_NAME, mode='r') as file:
        reader = csv.DictReader(file)
        expenses = list(reader)
    if expenses:
        for expense in expenses:
            st.write(f"{expense['Date']} - {expense['Category']}: Rs. {expense['Amount']} ({expense['Description']})")
    else:
        st.info("No expenses recorded yet. Start adding your expenses!")
if expenses:
    st.dataframe(expenses, use_container_width=True)