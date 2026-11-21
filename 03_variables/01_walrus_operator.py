'''
:=   introduced in python 3. is an assignment expression operator
'''



def very_slwo_func():
    print("Something....")
    print("Something....")
    print("Something....")
    print("Something....")
    print("Something....")
    print("Something....")
    print("Something....")
    return 7


# ## here we are executing function two times
# if(very_slwo_func() > 10):
#     print(very_slwo_func())
# else:
#     print("Its not greater than 10")



if  ( ( a:=very_slwo_func()) > 10 ):
    print(a)
else:
    print("its not")



## with the use of walrus operator we are also collecting value
## in the data variable, call once
while ( data := int(input("Enter number : "))):
    if data>10:
        break
    else:
        print("Hello ")