"""
My Buildathon 2 project (Streamlit)
Project Name: PocketPulse — Daily Expense & Budget Tracker

Run (terminal inside the project-streamlit folder):
    streamlit run app.py
"""

import streamlit as st
import pandas as pd

# ---------- 1. Page setup ----------
st.set_page_config(page_title="PocketPulse", page_icon="💸")

# ---------- 2. Memory (session_state) ----------
if "expenses" not in st.session_state:
    st.session_state.expenses = []

if "budget" not in st.session_state:
    st.session_state.budget = 2000

# ---------- 3. Sidebar (optional) ----------
with st.sidebar:
    st.header("About")
    st.write("PocketPulse helps students and creators track daily spending against a set budget.")
    st.divider()
    st.session_state.budget = st.number_input(
        "Set Daily Budget (₹)", min_value=100, max_value=100000, value=st.session_state.budget, step=100
    )
    if st.button("Reset All Data"):
        st.session_state.expenses = []
        st.rerun()

# ---------- 4. Title ----------
st.title("💸 PocketPulse")
st.caption("Log your daily expenses, monitor remaining budget, and spot spending habits instantly.")

# ---------- 5. Inputs ----------
col1, col2 = st.columns(2)
with col1:
    item_name = st.text_input("What did you buy?", placeholder="e.g., Filter Coffee, Metro Ticket")
    category = st.selectbox("Category", ["Food & Drinks", "Transport", "Study & Tech", "Entertainment", "Other"])
with col2:
    amount = st.number_input("Amount (₹)", min_value=1, max_value=50000, value=50, step=10)
    priority = st.slider("Necessity Level (1 = Want, 5 = Need)", min_value=1, max_value=5, value=3)

# ---------- 6. Action + logic ----------
if st.button("Add Expense", type="primary"):
    if item_name.strip():
        st.session_state.expenses.append({
            "Item": item_name.strip(),
            "Category": category,
            "Amount (₹)": amount,
            "Need Score": f"{priority}/5"
        })
        st.success(f"Added ₹{amount} for {item_name}!")
    else:
        st.warning("Please enter an item name first.")

# ---------- 7. Output ----------
st.divider()

total_spent = sum(entry["Amount (₹)"] for entry in st.session_state.expenses)
remaining = st.session_state.budget - total_spent

m1, m2, m3 = st.columns(3)
m1.metric("Total Budget", f"₹{st.session_state.budget:,}")
m2.metric("Total Spent", f"₹{total_spent:,}")
m3.metric("Remaining", f"₹{remaining:,}", delta=f"{remaining:,}", delta_color="normal")

if remaining < 0:
    st.error("⚠️ You have exceeded your budget!")

st.subheader("Spending Breakdown")
if st.session_state.expenses:
    df = pd.DataFrame(st.session_state.expenses)
    
    # Bar chart grouped by category
    category_totals = df.groupby("Category")["Amount (₹)"].sum()
    st.bar_chart(category_totals)
    
    # Clean expense log table
    st.subheader("Expense History")
    st.table(df)
else:
    st.info("No expenses logged yet. Add your first expense above!")
