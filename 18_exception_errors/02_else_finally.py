


a = 10
b = 0

try:
    c = a / b

except Exception as e:
    print(e)

else:
    print("I am good, ony when try executed")

finally:
    print("Always executed")




def sum(a,b):
    try:
        c = a  / b
        return c
    except Exception as e:
        return None
    finally:
        print("Event after error in try, this would execute ")


sum(10, 0 )