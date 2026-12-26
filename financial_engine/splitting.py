# Assignment 6C - Expense Splitting and Balances

def calculate_equal_split(total, members):

    if len(members) == 0:
        return {}

    equal = total // len(members)
    remainder = total % len(members)

    equal_split = {}

    for payer in members:
        if remainder > 0:
            equal_split[payer] = equal + 1
            remainder -= 1
        else:
            equal_split[payer] = equal

    return equal_split


def calculate_balances(contributions, shares):
    balances = {}

    for payer in shares:
        balance = contributions.get(payer, 0) - shares[payer]
        balances[payer] = balance

    return balances


def display_balances(balances):

    for payer, balance in balances.items():

        if balance > 0:
            print(f"{payer} should receive ₹{balance / 100:.2f}")

        elif balance == 0:
            print(f"{payer} is settled.")

        else:
            print(f"{payer} owes ₹{abs(balance) / 100:.2f}")


if __name__ == "__main__":

    members = ["Aditya", "Aryan", "Rahul"]

    contributions = {
        "Aditya": 90000,
        "Aryan": 30000,
        "Rahul": 0
    }

    # All monetary amounts are stored in paise

    total = 120000

    shares = calculate_equal_split(total, members)

    print("Equal shares:")
    print(shares)

    balances = calculate_balances(contributions, shares)

    print("\nBalances:")
    print(balances)

    print("\nSettlement status:")
    display_balances(balances)

    # Testing

    assert calculate_equal_split(120000, members) == {
        "Aditya": 40000,
        "Aryan": 40000,
        "Rahul": 40000
    }

    assert calculate_equal_split(120008, members) == {
        "Aditya": 40003,
        "Aryan": 40003,
        "Rahul": 40002
    }

    assert calculate_balances(contributions, shares) == {
        "Aditya": 50000,
        "Aryan": -10000,
        "Rahul": -40000
    }

    assert calculate_equal_split(0, members) == {
        "Aditya": 0,
        "Aryan": 0,
        "Rahul": 0
    }

    assert calculate_equal_split(0, []) == {}

    assert calculate_balances(
        {"Aditya": 1000},
        {"Aditya": 500, "Aryan": 500}
    ) == {"Aditya": 500, "Aryan": -500}

    assert sum(shares.values()) == total
    assert sum(balances.values()) == 0

    print("\nAll tests passed!")