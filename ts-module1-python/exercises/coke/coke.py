# A drink costs 50. Accept coins of 25, 10 and 5 until it is paid.

amount_due = 50

while amount_due > 0:
    print(f"Amount Due: {amount_due}")
    try:
        user_coin = int(input("How much did you want to pay, only 25, 10 and 5 coin are accepted? "))
    except ValueError:
        print("Input an integer")
    else:
        if user_coin in [25, 10, 5]:
            amount_due -= user_coin
change_owed = abs(amount_due)
print(f"Change Owed: {change_owed}")