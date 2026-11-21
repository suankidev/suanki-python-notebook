
'''
Types of scope
local:
global:
'''

'''global variable defined here'''
z = 8
def sum(a, b):
    '''a and b and c and z are local variable
    and destroyed after this funciton returns'''
    c = a + b
    z = 1
    return c




print(sum(4,6))

## throw an error : NameError: name 'a' is not defined
# print(a)


