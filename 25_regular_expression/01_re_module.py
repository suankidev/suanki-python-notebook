'''

Python's RE module 
for pattern matching with regular expressions.

https://pynative.com/python/regex/


re.compile('pattern')	   Compile a regular expression pattern provided as a string into a re.Pattern object.

re.search(pattern, str) 	Search for occurrences of the regex pattern inside the target string and return only the first match.

re.match(pattern, str)	    Try to match the regex pattern at the start of the string. 
                            It returns a match only if the pattern is located at the beginning of the string.

re.fullmatch(pattern, str)	Match the regular expression pattern to the entire string from the first to the last character.

re.findall(pattern, str)	Scans the regex pattern through the entire string and returns all matches.

re.finditer(pattern, str)	Scans the regex pattern through the entire string and returns an iterator yielding match objects.

re.split(pattern, str)	     It breaks a string into a list of matches as per the given regular expression pattern.

re.sub(pattern, replacement, str)	Replace one or more occurrences of a pattern in the string with a replacement.

re.subn(pattern, replacement, str)	Same as re.sub(). The difference is it will return a tuple of two elements.
First, a new string after all replacement, and second the number of replacements it has made.

'''
import re

regex_pattern = re.compile(r"\d{3}")


str1 = "Emma's luck numbers are 251 761 231 451"

print(type(regex_pattern))
result = regex_pattern.findall(string=str1)
print(result)

re.findall(regex_pattern,str1)



str2 = "Kelly's luck numbers are 111 212 415"
result =  regex_pattern.findall(str2)
print(result)


## you can directly also use findall , python will compile the pattern


result = re.findall(r'\d{3}',str2)

print(result)