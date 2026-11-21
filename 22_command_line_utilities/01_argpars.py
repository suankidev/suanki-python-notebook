'''

The argparse module is Python's standard library for building robust 
command-line interfaces. It parses arguments passed through the terminal, automatically converts data types, generates help messages,
 and issues errors when users provide invalid inputs.

The 4 Steps of argparse
Every script using argparse follows a predictable four-step structure:

1. Import and Initialize: Create the parser object.

2. Add Arguments: Define the expected command-line arguments.

3. Parse: Tell the parser to read the inputs from the terminal.

4. Use: Access the parsed data in your script.

'''


import argparse



## Initialize the parser
parser = argparse.ArgumentParser(
    prog="CalculatorApp",
    description="A calculator program "
)


## add argument

parser.add_argument("num1", type=float, help="Number one to add ")
parser.add_argument("num2", type=float, help="Number two to add ")
parser.add_argument("operation", 
                    type=str,
                    choices=["add","sub","div","mul"],
                    help="operation must be 'add','sub'..")

## pars the argument from terminal

args = parser.parse_args()

print(args)
result = None

match args.operation:
    case "add":
        result = args.num1 + args.num2
    case "sub":
        result = args.num1 - args.num2
    case "div":
        result = args.num1 / args.num2
    case "mul":
        result = args.num1 * args.num2
    case _:
        result = "Invalid operation"


print(result)


if __name__ == "main":
    print("run standalone!")
