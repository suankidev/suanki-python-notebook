'''
Method	Description
count()	Returns the number of times a specified value occurs in a tuple
index()	Searches the tuple for a specified value and returns the position of where it was found
'''

t = (10, 20,20,30,20,40)

print(t.count(20))

print(t.index(20))


## work with function


def sum_of_number(a):
    print(a, type(a))

sum_of_number(t)

print("="*20)

def sum_of_numer_2(a, b, c, d, e, f):
    print(a, b, c, d, e, f)

sum_of_numer_2(*t)