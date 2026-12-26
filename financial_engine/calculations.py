# Assignment 6A - Financial Calculations

def calculate_total(expenses):
    total = 0

    for expense in expenses.values():
        total += expense["amount"]

    return total


def member_total(expenses, member):
    expense_payer = 0

    for expense in expenses.values():
        payer = expense["payer"]
        amount = expense["amount"]

        if payer == member:
            expense_payer += amount

    return expense_payer


def category_total(expenses, category):
    category_expense = 0

    for expense in expenses.values():
        category_o = expense["category"]
        amount = expense["amount"]

        if category_o == category:
            category_expense += amount

    return category_expense


def calculate_percentage(amount, total):
    if total == 0:
        return None

    percentage = (amount / total) * 100

    return round(percentage, 2)


if __name__ == "__main__":

    expenses = {
        101: {"payer": "Aditya", "category": "Food", "amount": 600},
        102: {"payer": "Aryan", "category": "Transport", "amount": 250},
        103: {"payer": "Aditya", "category": "Accommodation", "amount": 400},
        104: {"payer": "Aryan", "category": "Food", "amount": 150},
        105: {"payer": "Rahul", "category": "Transport", "amount": 500},
        106: {"payer": "Rahul", "category": "Food", "amount": 300}
    }

    total_expenditure = calculate_total(expenses)
    print("Total expenditure:", total_expenditure)

    expense_member = member_total(expenses, "Aditya")
    print("Expense by Aditya:", expense_member)

    expense_category = category_total(expenses, "Food")
    print("Expense in Food:", expense_category)

    percentage = calculate_percentage(expense_member, total_expenditure)
    print("Aditya's contribution:", percentage, "%")

    # Testing

    assert calculate_total(expenses) == 2200
    assert calculate_total({}) == 0

    assert member_total(expenses, "Aditya") == 1000
    assert member_total(expenses, "Aryan") == 400
    assert member_total(expenses, "Rahul") == 800
    assert member_total(expenses, "Aman") == 0

    assert category_total(expenses, "Food") == 1050
    assert category_total(expenses, "Transport") == 750
    assert category_total(expenses, "Shopping") == 0

    assert calculate_percentage(1000, 2200) == 45.45
    assert calculate_percentage(0, 0) is None

    print("All tests passed!")