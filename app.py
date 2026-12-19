# Import the tools used to build the page and work with the Excel workbook.
import streamlit as st
import pandas as pd
from pathlib import Path
from datetime import date, timedelta

# Set the Excel file name and the columns used in the tracker.
excel_file = Path("expenses.xlsx")
column_names = ["Date", "Description", "Category", "Amount", "Claimed"]

# Set the page title and use the full browser width.
st.set_page_config(page_title="Personal Expense & Claim Tracker", page_icon="🌿", layout="wide")

# Add a gentle mint theme and let the page use the available browser width.
st.markdown(
    """
    <style>
    .stApp { background-color: #f3fbf6; }
    .block-container {
        max-width: 100%;
        padding-top: 1.5rem;
        padding-left: 2rem;
        padding-right: 2rem;
    }
    h1, h2, h3 { color: #245b48; }
    div[data-testid="stMetric"] {
        background-color: #e2f3e9;
        border: 1px solid #c5e4d1;
        padding: 14px;
        border-radius: 12px;
    }
    div[data-testid="stForm"] {
        background-color: #ffffff;
        border: 1px solid #d6eadf;
        padding: 16px;
        border-radius: 12px;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# Create five Singapore-style sample expenses the first time the app is opened.
def create_sample_expenses():
    today = date.today()
    sample_rows = [
        [today - timedelta(days=4), "Lunch at food court", "Meals", 8.50, True],
        [today - timedelta(days=3), "MRT and bus travel", "Transport", 3.20, False],
        [today - timedelta(days=2), " kopi and breakfast", "Meals", 5.80, False],
        [today - timedelta(days=1), "Office stationery", "Office Supplies", 12.90, True],
        [today, "Taxi after late meeting", "Transport", 18.60, False]
    ]
    sample_data = pd.DataFrame(sample_rows, columns=column_names)
    sample_data.to_excel(excel_file, index=False)

# Create the Excel workbook with sample expenses if it does not exist.
if not excel_file.exists():
    create_sample_expenses()

# Read the saved expenses from Excel into a table.
expenses_data = pd.read_excel(excel_file)
expenses_data["Date"] = pd.to_datetime(expenses_data["Date"]).dt.date
expenses_data["Claimed"] = expenses_data["Claimed"].fillna(False).astype(bool)

# Show the app heading and a short instruction.
st.title("🌿 Personal Expense & Claim Tracker")
st.caption("Record your daily spending, keep track of claims, and save everything in expenses.xlsx.")

# Divide the page into a smaller entry area and a wider summary and table area.
left_column, right_column = st.columns([1, 2], gap="large")

# Show a simple form on the left for adding a new expense.
with left_column:
    st.subheader("Add a new expense")
    with st.form("new_expense_form", clear_on_submit=True):
        expense_date = st.date_input("Date", value=date.today())
        expense_description = st.text_input("Description", placeholder="For example, lunch with a client")
        expense_category = st.selectbox(
            "Category",
            ["Meals", "Transport", "Office Supplies", "Travel", "Other"]
        )
        expense_amount = st.number_input("Amount (S$)", min_value=0.01, step=0.50, format="%.2f")
        expense_claimed = st.checkbox("Already claimed")
        add_expense_button = st.form_submit_button("Add expense", use_container_width=True)

    # Check the description and amount before saving the new expense.
    if add_expense_button:
        if expense_description.strip() == "":
            st.error("Please enter a description.")
        else:
            new_expense = pd.DataFrame(
                [[expense_date, expense_description.strip(), expense_category, expense_amount, expense_claimed]],
                columns=column_names
            )
            expenses_data = pd.concat([expenses_data, new_expense], ignore_index=True)
            expenses_data.to_excel(excel_file, index=False)
            st.success("Expense saved to expenses.xlsx.")
            st.rerun()

# Show spending totals and the editable expense table on the right.
with right_column:
    st.subheader("Expense summary")
    total_spent = expenses_data["Amount"].sum()
    metric_column, count_column = st.columns(2)
    metric_column.metric("Total Spent", f"S$ {total_spent:,.2f}")
    count_column.metric("Number of Expenses", str(len(expenses_data)))

    # Add each category total to a simple list and display it.
    st.markdown("**Total by Category**")
    category_names = expenses_data["Category"].dropna().unique()
    for category_name in category_names:
        category_total = expenses_data.loc[
            expenses_data["Category"] == category_name, "Amount"
        ].sum()
        st.write(f"{category_name}: **S$ {category_total:,.2f}**")

    # Let you edit cells, tick claimed expenses, add rows, or delete rows in the table.
    st.subheader("All expenses")
    st.caption("Edit a cell directly; use the Claimed checkbox or the table's row menu to delete an entry.")
    edited_expenses = st.data_editor(
        expenses_data,
        width="stretch",
        hide_index=True,
        num_rows="dynamic",
        key="expense_table",
        column_config={
            "Date": st.column_config.DateColumn("Date", format="DD MMM YYYY"),
            "Description": st.column_config.TextColumn("Description", width="large"),
            "Category": st.column_config.SelectboxColumn(
                "Category",
                options=["Meals", "Transport", "Office Supplies", "Travel", "Other"]
            ),
            "Amount": st.column_config.NumberColumn(
                "Amount (S$)", min_value=0.01, format="S$ %.2f"
            ),
            "Claimed": st.column_config.CheckboxColumn("Claimed")
        }
    )

    # Save all table edits and deletions back to the Excel workbook.
    edited_expenses["Date"] = pd.to_datetime(edited_expenses["Date"]).dt.date
    edited_expenses.to_excel(excel_file, index=False)
