'''
*args is tuple of all value passeed to function

'''
def sum(a, b):
    print( a + b )



t = (10, 20)

sum(10, 20)
sum(*t)



### args
from functools import reduce
def sum_v2(*args):
    print(type(args), args)
    print( reduce(lambda x, y: x + y, args))


sum_v2(10,20,30)
sum_v2(10,20,30, 40)
