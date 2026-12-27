import sys

# Count the lines of code in a .py file given on the command line.
# Skip blank lines and comments. Exit with a message for wrong arguments or a missing file.


if len(sys.argv) < 2:
    sys.exit("Too few command-line arguments")

if len(sys.argv) > 2:
    sys.exit("Too many command-line arguments")

if not sys.argv[1].endswith(".py"):
    sys.exit("Not a Python file")

filename = sys.argv[1]
count = 0

try:
    with open (filename, "r") as file:
        for line in file:
            stripped = line.strip()
            if not stripped or stripped.startswith("#"):
                continue
            count += 1
except FileNotFoundError:
    sys.exit("File does not exist")

print(count)