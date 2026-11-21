


def repeat(n):
    def decorator(func):
        def wrapper(a):
            for i in range(n):
                func(a)
        return wrapper
    return decorator


@repeat(7)
def say_repeat(name):
    print(f"Hello {name}")



say_repeat("Sujeet")


'''

Decorators are a key feature in python that enable code resuability and cleaner function modifcation.
They are commonly used for:
- Logging
- Timing
- Authentication and authorizaiton
- Caching
- Reate Limiting
- input validation
- instrumentation

 framework like Flask and Django use decorators extensiverly for routing authentication and difining middleware
 
'''