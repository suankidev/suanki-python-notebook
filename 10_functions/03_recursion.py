## function call itself


def loop(num):
    if num < 0:
        return 
    else:
        print(num)
        loop(num-1)
    

loop(5)


'''
0 1 1 2 3 5 8 13 21 ...
print fibbonachi using recursion 

fib(0) = 0
fib(1) = 1
fib(2) = 1
fib(3) = 2
fib(4) = 3
fib(5) = 5
'''

fib_series = list()

def fib(n):
    # base case of recursion
    if n == 0 or n == 1:
        return n
    else:
        return fib(n-2) + fib(n -1)



print(fib(5))

'''
                fib(3)                 +         fib(4)
            fib(1) + fib(2)            +    fib(2)          +  fib(3)
                1  + fib(0) + fib(1)   +   fib(0) + fib(1)  +  fib(1)   +       fib(2)
                1  + fib(0) + fib(1)   +   fib(0) + fib(1)  +  fib(1)   +  fib(0)  + fib(1)

'''



