import shutil
import os

os.chdir("21_os_shutil/resources")

shutil.copy("a.txt","c.txt")

# exist_ok=True prevents FileExistsError if the folders already exist
os.makedirs("test/test1/test2/test3", exist_ok=True)

shutil.copy("a.txt", "test/a.txt")
shutil.copy("a.txt", "test/test1/a.txt")
shutil.copy("a.txt", "test/test1/test2/a.txt")
shutil.copy("a.txt", "test/test1/test2/test3/a.txt")

import time

time.sleep(5) #wait for 5 second and delete
shutil.rmtree("test")