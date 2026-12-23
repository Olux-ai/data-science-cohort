# Greeting starts with hello: $0. Starts with h: $20. Anything else: $100.

user_input = input("Greeting: ").strip(" ").lower()

if user_input.startswith("hello"):
    print("$0")
elif user_input.startswith("h"):
    print("$20")
else:
    print("$100")
    