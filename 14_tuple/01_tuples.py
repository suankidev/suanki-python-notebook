'''
Touples are ordered , but  immutable collections, allow duplicates
'''


favourite_tuple = (10,20,30,40,60)
hetrogeneous_tuple = ('apple', True, 10, 10.90)

print(favourite_tuple)
print(hetrogeneous_tuple)

# TypeEroor: 'tuple' objects does not support item assignment
# favourite_tuple[2] = 50


another_tuple = (5,)
empty_tuple = tuple()

print(type(another_tuple), type(empty_tuple))


## tuple unpacking

a,b,c = (10,20,30)

print(a,b,c)