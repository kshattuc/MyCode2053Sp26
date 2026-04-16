a=[10,20,30,40,50]
a.append(50)
a.append(5)
a.append(6)
a.append(7)
print(a)

#remove a given value
a.remove(50)
if 99 in a:
    a.remove(99)

#removes the last added element
a.pop()
print(a)

#remove element at an index place
a.pop(2)
print(a)

a.sort()
print(a)
a.reverse()
print(a)

slice=a[2:4]
print(slice)

b=a
print(a,b)
b[0]=99
print(a,b)

#to make a copy of list
b=a.copy()
b=a[:]
print(b[-2])

empty=[]
empty.append(5)

for val in a:
    if val >=20 and val<=100:
        empty.append(val)
print(empty)

#empty=[]
#empty[0]=50 - gets error - must add using append
#to get around this - must assign values to index you want to change
empty=[0]*5
empty[0]=50
print(empty)

squares=[]
for i in range(1,10):
    squares.append(i*i)
print(squares)

#list comprehensions
squares=[x*x for x in range (1,10) if x%2==0]
print(squares)
#[expression for item in sequence if condition]

#remember - sets do not allow duplicates
aset=set()
aset.add(1)
aset.add(1)
aset.add(2)
aset.add(3)
aset.add(3)
print(aset)
#can change a set to a list to get rid of duplicates
no_dups=set([1,1,1,2,2,2,3,3,3,33])
print(no_dups)
#not possible
#print(aset[1])

#dictionary
fav_foods={'kathleen':'tacos', 'steve':'pizza', 'savannah':'fries', 
           'michelle':'pasta','patrick':'ribs'}
print(fav_foods)

food=fav_foods['kathleen']
print(food)

if 'dan' in fav_foods:
    food=fav_foods['dan']
else:
    fav_foods['dan']='brownies'

#give default value if not exists
food=fav_foods.get('bob','pizza')
print(food)

for key,value in fav_foods.items():
    print(key,value)

for key in fav_foods:
    print(key)
#can use comprephension to create a new dictionary