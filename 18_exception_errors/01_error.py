


def sum():

    try:
        a = int(input("Enter number 1: "))
        b = int(input("Enter number 2: "))
        print(f"Sum is {a + b}")

    except Exception as e:
        print("Some error ocurred!")
        print(e)


    


def sum_1():
    try:
        a = int(input("Enter number 1: "))
        b = int(input("Enter number 2: "))
        print(f"Sum is {a + b}")
    
    except ValueError as e:
        print("Bad input")
    except Exception as e:
        print("Some error ocurred!")
        print(e)
    else:
        print("This gets executed , when no error in try block!")


###### Raise exeption and stop execution

def sum_2(a,b):
    if b == 0:
        raise ValueError("divisor Can not be 0")
    result = a / b
    print(result)

sum_2(10,0)