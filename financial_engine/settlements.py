# Assignment 6D - Settlement and Debt Simplification

def calculate_settlements(balances):

    if sum(balances.values()) != 0:
        return None

    remaining = balances.copy()

    creditors = []
    debtors = []
    settlements = []

    for member, balance in remaining.items():

        if balance > 0:
            creditors.append(member)

        elif balance < 0:
            debtors.append(member)

    i = 0
    j = 0

    while i < len(debtors) and j < len(creditors):

        debtor = debtors[i]
        creditor = creditors[j]

        debt = abs(remaining[debtor])
        credit = remaining[creditor]

        payment = min(debt, credit)

        settlements.append({
            "from": debtor,
            "to": creditor,
            "amount_paise": payment
        })

        remaining[debtor] += payment
        remaining[creditor] -= payment

        if remaining[debtor] == 0:
            i += 1

        if remaining[creditor] == 0:
            j += 1

    return settlements


if __name__ == "__main__":

    balances = {
        "Aditya": 50000,
        "Aryan": -10000,
        "Rahul": -40000
    }

    result = calculate_settlements(balances)

    print("Suggested settlements:")

    for payment in result:

        sender = payment["from"]
        receiver = payment["to"]
        amount = payment["amount_paise"] / 100

        print(f"{sender} should pay {receiver} ₹{amount:.2f}")

    # Testing

    assert calculate_settlements({}) == []

    assert calculate_settlements({
        "Aditya": 0,
        "Aryan": 0
    }) == []

    assert calculate_settlements({
        "Aditya": 500,
        "Aryan": -400
    }) is None

    assert calculate_settlements({
        "Aditya": 500,
        "Aryan": -500
    }) == [
        {"from": "Aryan", "to": "Aditya", "amount_paise": 500}
    ]

    # Testing multiple members

    multiple_balances = {
        "Aditya": 150000,
        "Aryan": 50000,
        "Rahul": -50000,
        "Aman": -50000,
        "Rohan": -100000
    }

    original = multiple_balances.copy()
    transactions = calculate_settlements(multiple_balances)

    for payment in transactions:

        assert payment["amount_paise"] > 0

        original[payment["from"]] += payment["amount_paise"]
        original[payment["to"]] -= payment["amount_paise"]

    assert all(balance == 0 for balance in original.values())

    assert multiple_balances == {
        "Aditya": 150000,
        "Aryan": 50000,
        "Rahul": -50000,
        "Aman": -50000,
        "Rohan": -100000
    }

    print("\nAll tests passed!")