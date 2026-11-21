
'''
Note: I have used a raw string to define a pattern like this r"\d". Always write your regex as a raw string.

'''
import re

target_str = "My roll number is 25"

res = re.findall(r"\d", target_str)

print(res)

res = re.findall(r"\d{2}", target_str)

print(res)