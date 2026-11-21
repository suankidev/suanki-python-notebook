'''
decorator in python is used to extend or enchance the existing 
function
'''
print("="*100)


'''decorator is a function that takes a function and create a new function
and call the func inside wrapper and return wrapper'''

def decorator(func):
    def wrapper():
        print("I am about to print hello....")
        func()
        print("I have executed the function")
    return wrapper


def say_hello():
    print("Hello")


say_hello()
print("="*100)
f = decorator(say_hello)
f()

print("="*100)
## use decorator keyword, you do not need to call decorator

@decorator
def sya_hello_v1():
    print("saying hallo")

sya_hello_v1()
print("="*100)