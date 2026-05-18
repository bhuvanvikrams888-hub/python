import os
import sys
import pathlib
import zipfile
dirName = input ("Enter Directory name to backup: ")
if not os.path.isdir(dirName):
    print("Directory", dirName, "doesn't exists")
    sys.exit(0)
curDir = pathlib. Path (dirName)
with zipfile.ZipFile("myzip.zip", mode="w") as archive:
    for filepath in curDir.rglob("*"):
       print (filepath)
       archive.write(filepath)
if os.path.isfile("myzip.zip"):
    print("Archive myzip.zip created successfully")
else:
    print("Error in creating zip archive")