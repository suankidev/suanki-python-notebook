

## what if file does not exist

try:

    with open("20_files_io.py/resources/e_books.txt", 'r') as file:

        f = file.read()

        print(f)

except Exception as e:
    print(f"file doesn't exist ")