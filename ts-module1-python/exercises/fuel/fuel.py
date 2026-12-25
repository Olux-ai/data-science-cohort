# Ask for a fraction like 3/4 and print the fuel level as a percent.
while True:
    fraction = input("Fraction: ")
    try:
        numerator_str, denominator_str = fraction.split("/")
        numerator = int(numerator_str)
        denominator = int(denominator_str)
        if denominator == 0:
            raise ZeroDivisionError
        if numerator < 0 or numerator > denominator:
            raise ValueError

        percent = round((numerator / denominator) * 100)
        break
    except (ValueError, ZeroDivisionError):
        print("Input must be a valid fraction like 3/4 with non-zero denominator.")


if percent <= 1:
    print("E")
elif percent >= 99:
    print("F")
else:
    print(f"{percent}")