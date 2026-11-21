
from decimal import Decimal, ROUND_HALF_UP

def avg(a,b,c):
    return (a + b + c)/3.0


result = avg(1,2,3)


rounded = Decimal(result).quantize(Decimal("0.001"), rounding=ROUND_HALF_UP)

print(round(result,4))
print(rounded)
print(avg(1,3,4))




### Types of argumens

# Positional arguments
def greeting_positional_argument_test(name,age):
    print( f'''Hello {name} you are {age} year old''')


greeting_positional_argument_test('Sujeet', 28)


# default arguments

def greeting_default_argument(name, age, location='Pune'):
    print(f'''Hello {name} you are {age} year old , welcome to {location}''')


greeting_default_argument('Sujeet', 28)


# keyword argumenst


def greeting_keyword_argument(name, age, location):
    print(f'''Hello {name} you are {age} year old , welcome to {location}''')

greeting_keyword_argument(location='Pune', name='Sujeet', age=28)
greeting_keyword_argument( name='Sujeet', age=28, location='Pune',)
