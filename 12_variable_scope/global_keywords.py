
''' but what if we want to update the z we use global'''

z = 3

def sum(a, b):
    print("Sum of provided number is")
    c = a + b

    # global keyword now refer to global z and not create a local variable
    global z
    z = 0
    return c





print(sum(4,6)) # 10

print(z) # 0



'''global variable usage is discourage b/c of debugging issue'''
