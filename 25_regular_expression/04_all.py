#%%

## The Match object methods

'''
group()	Return the string matched by the regex pattern. See capturing groups.
groups()	Returns a tuple containing the strings for all matched subgroups.
start()	Return the start position of the match.
end()	Return the end position of the match.
span()	Return a tuple containing the (start, end) positions of the match

'''

#%%

'''
As you know, the match() and search() method returns a re.Match object if a match found. 
Let’s see the structure of a re.Match object.


re.Match object; span=(0, 4), match='Emma'
'''

#%%
import re

res = re.search(r"\w", "Jessica and kelly")

print(res.group() )

print(res.start())

print(res.end())

print(res.span())


# %%


res = re.match(r"\w", "Jessica and kelly")

print(res.group() )

print(res.start())

print(res.end())

print(res.span())


#%%