

import re

print("="*20)

target_string = "Jessa salary is 80005$"

## pattern to match any charector
## match: any charecter at the begining of string
res = re.match(r"\w", target_string)
print(res.group())


print("="*20)

# search regex pattern anywhere inside string
# pattern to search any digit
res = re.search(r"\d", target_string)
print(res.group()) # Output 8

print("="*20)

# pattern to find all digits
res = re.findall(r'\d',target_string)
print(res) # Output ['8', '0', '0', '0']

print("="*20)

# regex to split string on whitespaces
res = re.split(r'\s', target_string)
print(res)

print("="*20)

# regex for replacement
# replace space with hyphen
res = re.sub(r'\s',"-",target_string)
print(res)

print("="*20)