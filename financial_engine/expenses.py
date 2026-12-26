from financial_engine.calculations import calculate_total, calculate_percentage


# Task 1 - Add expense
def add_expense(expenses, expense_id, payer, category, amount):
    if expense_id in expenses:
        return False

    if amount <= 0:
        return False

    if payer.strip() == "":
        return False

    if category.strip() == "":
        return False

    expenses[expense_id] = {
        "payer": payer,
        "category": category,
        "amount": amount
    }

    return True


# Task 2 - Delete expense
def delete_expense(expenses, expense_id):
    if expense_id in expenses:
        del expenses[expense_id]
        return True

    return False


# Task 3 - Update amount
def update_amount(expenses, expense_id, new_amount):
    if expense_id not in expenses:
        return False

    if new_amount <= 0:
        return False

    expenses[expense_id]["amount"] = new_amount

    return True


# Task 4 - View expenses
def view_expenses(expenses):
    return expenses


# Task 5 - Member-wise expenses
def member_wise_expenses(expenses):
    member_totals = {}

    for expense in expenses.values():
        payer = expense["payer"]
        amount = expense["amount"]

        if payer in member_totals:
            member_totals[payer] += amount
        else:
            member_totals[payer] = amount

    return member_totals


# Task 6 - Category-wise expenses
def category_wise_expenses(expenses):
    category_totals = {}

    for expense in expenses.values():
        category = expense["category"]
        amount = expense["amount"]

        if category in category_totals:
            category_totals[category] += amount
        else:
            category_totals[category] = amount

    return category_totals


# Task 7 - Highest contributor
def highest_contributor(expenses):
    contributor = "unknown"
    highest_contribution = 0

    member_totals = member_wise_expenses(expenses)

    for payer in member_totals:
        amount = member_totals[payer]

        if amount > highest_contribution:
            highest_contribution = amount
            contributor = payer

    return contributor, highest_contribution


# Task 8 - Contribution percentages
def contribution_percentages(expenses):
    member_totals = member_wise_expenses(expenses)
    total = calculate_total(expenses)

    percentages = {}

    for payer, amount in member_totals.items():
        percentage = calculate_percentage(amount, total)
        percentages[payer] = percentage

    return percentages


if __name__ == "__main__":

    expenses = {}

    add_expense(expenses, 101, "Aditya", "Food", 600)
    add_expense(expenses, 102, "Rahul", "Travelling", 100)
    add_expense(expenses, 103, "Rahul", "Accommodation", 300)

    update_amount(expenses, 102, 900)

    print("All expenses:")
    print(view_expenses(expenses))

    print("\nMember-wise expenses:")
    print(member_wise_expenses(expenses))

    print("\nCategory-wise expenses:")
    print(category_wise_expenses(expenses))

    print("\nHighest contributor:")
    print(highest_contributor(expenses))

    print("\nContribution percentages:")
    print(contribution_percentages(expenses))

    # Testing

    assert member_wise_expenses(expenses) == {
        "Aditya": 600,
        "Rahul": 1200
    }

    assert category_wise_expenses(expenses) == {
        "Food": 600,
        "Travelling": 900,
        "Accommodation": 300
    }

    assert highest_contributor(expenses) == ("Rahul", 1200)

    assert contribution_percentages(expenses) == {
        "Aditya": 33.33,
        "Rahul": 66.67
    }

    assert add_expense(expenses, 101, "Aryan", "Food", 500) is False
    assert update_amount(expenses, 999, 500) is False
    assert update_amount(expenses, 102, -100) is False
    assert delete_expense(expenses, 999) is False

    print("\nAll tests passed!")