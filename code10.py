from math import sqrt
myList=[]
tot=0
n=int(input('enter the number of items:'))
print('enter',n,'the items:')
for i in range(n):
    item = int(input())
    myList +=[item] #this adds the item to the list
    tot +=item
mean=tot/n
tot=0
for item in myList:
    tot +=(item -mean)*(item-mean)
var= tot / n
std=sqrt(var)
print("mean =",mean)
print("variance =",var)
print("standard deviation=",std)