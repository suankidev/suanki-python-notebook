print("="*10)

print("appending to the file..")


f = open("20_files_io.py/resources/e_book.txt", 'a')

favourite_string = '''
hello this is additional information about John Doe
- His favourite music is lala la land
- His favourite movie is Mission impossible
'''

f.write(favourite_string)

f.close

print("="*10)

