fname = input("Enter the filename to sort: ")
for line in lineList:
if not os.path.isfile(fname):
import os.path
import sys
infile = open(fname, "r")
infile.close()
lineList = []
lineList.append(line.strip())
lineList.sort()
lines = infile.readlines()
outfile = open("sorted_" + fname, "w")
outfile.close()
outfile.write(line + "\n")
print("File", fname, "doesn't exist")
print("\nSorted Lines:")
print("\nSorted content written to file:", "sorted_" + fname)
print(line)
sys.exit(0)