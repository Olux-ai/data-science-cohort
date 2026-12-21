#print("Hello, World!")
"""
THE TERMINAL
Commands you will use every day
# Mac Terminal        | Git Bash            | PowerShell          | What it does
# --------------------|---------------------|---------------------|-------------------------------------------
# pwd                 | pwd                 | pwd                 | Show the folder you are in
# ls                  | ls                  | ls                  | List the files in this folder
# cd Documents        | cd Documents        | cd Documents        | Go into a folder (cd .. up, cd ~ home)
# mkdir module1       | mkdir module1       | mkdir module1       | Make a new folder
# touch hello.py      | touch hello.py      | New-Item hello.py   | Make an empty file
# code .              | code .              | code .              | Open this folder in VS Code
# python3 hello.py    | python hello.py     | python hello.py     | Run a Python program
# pip3 install cowsay | pip install cowsay  | pip install cowsay  | Install a package
# clear               | clear               | clear               | Clear the screen
# Ctrl + C            | Ctrl + C            | Ctrl + C            | Stop a program that is stuck

"""

# Ask the user for their name and store it in a variable
name = input("What is your name? ")

# Say hello to the user
print("hello,", name)

# Strings and F-strings
# Three ways to join text: +, a comma, an f-string.
name = input("What is your name? ").strip().title()

print("Hello," + name)

# using f-string
print(f"Hello, {name}")

#Using comma
print("Hello,", name)

first, last = name.split(" ")
print(f"Hello, {first}")



# Functions 
# Many function can be pass to the main function.
def main():
    name = input("What's your name? ")
    place = input("What is the name of your city? ")
    hello(name)
    welcome(place)


def hello(to="World"):
    print(f"Hello, {to}")

def welcome(to):
    print(f"Welcome to {to}")

main()


def main():
    x = int(input("what's x? "))
    print(f"x square is {square(x)} ")

def square(n):
    return( n * n )

main()