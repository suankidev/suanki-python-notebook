import os

print("="*20)
print("## list directory")
current_dir = os.getcwd()

print(f"current working directory: {current_dir}")

print("="*20)

print("## change the directory")

os.chdir("21_os_shutil/resources")

print(f"current working directory: {os.getcwd()}")

print("="*20)

print("## create a new direcotry")

## you will get error if rerun File exists
## check before creating directory
if not os.path.isdir("test_directory"):
    os.mkdir("test_directory")

print("="*20)

print("### list file and directory")

files = os.listdir(".")
print(f"file in current directory \n {files}")


print("="*20)