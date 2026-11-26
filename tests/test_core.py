from splitter import split_equal, balances, settle_up


def test_split_equal_even_amount():
    assert split_equal(1200, ["Asha", "Ravi", "Meena"]) == {"Asha": 400.0, "Ravi": 400.0, "Meena": 400.0}


def test_balances_one_payer():
    expenses = [{"paid_by": "Asha", "amount": 900, "split_between": ["Asha", "Ravi", "Meena"]}]
    assert balances(expenses) == {"Asha": 600.0, "Ravi": -300.0, "Meena": -300.0}


def test_settle_up_trip():
    expenses = [
        {"paid_by": "Asha", "amount": 900, "split_between": ["Asha", "Ravi", "Meena"]},
        {"paid_by": "Ravi", "amount": 300, "split_between": ["Asha", "Ravi", "Meena"]},
    ]
    payments = settle_up(expenses)
    assert sorted(payments) == [("Meena", "Asha", 400.0), ("Ravi", "Asha", 100.0)]
