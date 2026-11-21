
import calculator



result = calculator.add(10,20)

print(result)



from calculator import calculate

result = calculate(10,20,"divide")

print(result)


import math

print(math.sqrt(10))


'''
Internal module: Build in modules
Exernal module: rquests , langchain , install it using pip
'''


import math
import os
import sys


print(sys.argv)
print(os.environ)