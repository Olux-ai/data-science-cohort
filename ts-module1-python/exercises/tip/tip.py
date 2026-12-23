# Ask for a meal cost and a tip percentage. Print the tip.

dollars_to_float = float(input("What is the cost of the meal? "))
percent_to_float = float(input("What is the the tip percentage? "))
result = (dollars_to_float * percent_to_float) / 100

print(f"${result :.2f}")