import argparse

# 1. Initialize the parser
parser = argparse.ArgumentParser(
    prog="GreetingApp",
    description="A simple script to demonstrate argparse."
)

# 2. Add Arguments

# Positional Argument (Required, order matters)
parser.add_argument("name", help="The name of the user to greet.")

# Optional Argument (Key-value pair, order doesn't matter)
# type=int automatically converts the string input to an integer
# default=18 provides a fallback if the user doesn't specify this flag
parser.add_argument("-a", "--age", type=int, default=18, help="The user's age.")

# Boolean Flag (Action 'store_true' means if the flag is typed, it's True. Otherwise False)
parser.add_argument("-v", "--verbose", action="store_true", help="Enable verbose output.")

# 3. Parse the arguments from the terminal
args = parser.parse_args()

# 4. Use the arguments via dot notation (args.name, args.age, args.verbose)
print(f"Hello, {args.name}!")

if args.verbose:
    print(f"Verbose mode enabled: You are {args.age} years old.")