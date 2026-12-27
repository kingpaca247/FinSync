import streamlit as st

from financial_engine.expenses import add_expense, delete_expense
from financial_engine.calculations import calculate_total, member_total, category_total
from financial_engine.splitting import calculate_equal_split, calculate_balances

st.set_page_config(page_title="FinSync Lite", layout="wide")

if "group" not in st.session_state:
    st.session_state["group"] = None

st.title("FinSync Lite")


if st.session_state["group"] is None:

    st.header("Create New Group")

    col1, col2 = st.columns(2)

    name = col1.text_input("Enter your name")
    group = col2.text_input("Enter group name")

    if st.button("Create Group"):
        if name.strip() == "" or group.strip() == "":
            st.error("Please fill every field")

        else:
            st.session_state["group"] = {
                "name": group.strip(),
                "members": [name.strip()],
                "expenses": {}
            }

            st.rerun()


if st.session_state["group"] is not None:

    group_data = st.session_state["group"]
    people = group_data["members"]
    expenses = group_data["expenses"]

    categories = ["Food", "Transport", "Accommodation", "Shopping", "Other"]

    st.subheader(group_data["name"])

    tab1, tab2, tab3, tab4 = st.tabs(
        ["Dashboard", "Members", "Expenses", "Balances"]
    )


    # Members

    with tab2:

        st.header("Add Member")

        new_member = st.text_input("Enter member name")

        if st.button("Add Member"):

            if new_member.strip() == "":
                st.error("Enter a name")

            elif new_member.strip() in people:
                st.error("Member already exists")

            else:
                people.append(new_member.strip())
                st.success("Member added")

        st.subheader("Registered Members")

        for member in people:
            st.write(member)


    # Expenses

    with tab3:

        st.header("Add Expense")

        col1, col2, col3 = st.columns(3)

        payer = col1.selectbox("Paid by", people)
        category = col2.selectbox("Category", categories)

        amount = col3.number_input(
            "Amount (₹)", min_value=0.0, max_value=1000000.0
        )

        expense_id = max(expenses, default=100) + 1

        if st.button("Add Expense"):

            if amount <= 0:
                st.error("Amount must be greater than zero")

            else:
                amount_paise = round(amount * 100)

                result = add_expense(
                    expenses, expense_id, payer, category, amount_paise
                )

                if result:
                    st.success("Expense added")
                else:
                    st.error("Could not add expense")


        st.header("Delete Expense")

        if not expenses:
            st.info("No expenses available")

        else:
            selected_id = st.selectbox(
                "Select expense ID", list(expenses.keys())
            )

            if st.button("Delete Expense"):

                result = delete_expense(expenses, selected_id)

                if result:
                    st.success("Expense deleted")
                else:
                    st.error("Could not delete expense")


        st.header("Recorded Expenses")

        rows = []

        for expense_id, expense in expenses.items():

            rows.append({
                "ID": expense_id,
                "Paid By": expense["payer"],
                "Category": expense["category"],
                "Amount (₹)": expense["amount"] / 100
            })

        if rows:
            st.dataframe(rows, hide_index=True)
        else:
            st.info("No expenses recorded")


    # Calculations

    total_paise = calculate_total(expenses)
    total_rupees = total_paise / 100
    total_members = len(people)

    contributions = {}

    for member in people:
        contributions[member] = member_total(expenses, member)

    shares = calculate_equal_split(total_paise, people)

    balances = calculate_balances(contributions, shares)


    # Dashboard

    with tab1:

        st.header("Group Overview")

        col1, col2, col3 = st.columns(3)

        col1.metric("Total Expenditure", f"₹{total_rupees:.2f}")

        col2.metric("Total Members", total_members)

        average = total_rupees / total_members

        col3.metric("Average Share", f"₹{average:.2f}")


        st.header("Category-wise Expenditure")

        category_expenses = {}
        chart_data = []

        for cat in categories:

            cat_amount = category_total(expenses, cat) / 100

            category_expenses[cat] = cat_amount

            chart_data.append({
                "Category": cat,
                "Amount": cat_amount
            })

        st.bar_chart(chart_data, x="Category", y="Amount")

        if total_paise > 0:

            highest = max(category_expenses, key=category_expenses.get)

            st.write(
                f"Highest expenditure: {highest} "
                f"(₹{category_expenses[highest]:.2f})"
            )


    # Balances

    with tab4:

        st.header("Member Contributions")

        for member, paid in contributions.items():

            if total_paise > 0:
                fraction = paid / total_paise
            else:
                fraction = 0.0

            st.write(
                f"{member}: ₹{paid / 100:.2f} "
                f"({fraction * 100:.1f}%)"
            )

            st.progress(fraction)


        st.header("Equal Expense Split")

        for member, share in shares.items():
            st.write(f"{member}: ₹{share / 100:.2f}")


        st.header("Member Balances")

        for member, balance in balances.items():

            if balance > 0:
                st.success(
                    f"{member} should receive ₹{balance / 100:.2f}"
                )

            elif balance < 0:
                st.error(
                    f"{member} needs to pay ₹{abs(balance) / 100:.2f}"
                )

            else:
                st.info(f"{member} is fully settled")