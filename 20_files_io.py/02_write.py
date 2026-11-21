print("="*10)
print("writing files in python")


f = open("20_files_io.py/resources/e_book.txt", "w")

favourite_string = """
 John Doe is nice guy. He lives in Nyc and he works with python
 His favourite package is Pandas
"""

f.write(favourite_string)


f.close()
