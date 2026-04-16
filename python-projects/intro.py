print("Hello World!")

# single line comment
'''
write comments
line 2
line 3
'''

x=10
y=1.5
z=2
x="hello"
x=100//10
print(x)
x=int(y)
print(x)

min_value=min(1,3)
min_value=min(4,3,5,6)

r=2**4
r=pow(2,4)
print(r)

if x>10:
    x=5
    y=100

if x>10 and y<5:
    x=0
    y=100

if x>10 or y>5:
    x=0
    y=100
if x>10:
    print(10)
elif y>10:
    print("y")
else:
    print("neither")

for i in range(5):
    print(i)
list=[1,2,3,4,5]

for i in range(1,len(list)):
    print(i, list[i])

for i in range(len(list)-1,-1,-1):
    print(i, list[i])

for i, val in enumerate(list):
    print(i,val)

for val in list:
    print(val)

count=0
while count<10:
    print(count)
    count+=1

#loop practice
for i in range(1,20):
    if i%3==0:
        print(i)

count=1
sum=0
while count<51:
    if count%2==0:
        sum=sum+count
    count+=1
print(sum)

numbers=[5,8,2,15,10,3,7]
for val in numbers:
    if val>5:
        print(val, end= " ")

list = [1,2,3,4,5]
list2 = []
list2.append(list[0])
for i in range(1,len(list)):
    list2.append(list2[i-1]+list[i])
print(list2)

#functions!
def hello():
    print("Hello World!")
hello()

def greeting(name="buddy"):
    print("Hello", name)
greeting("Bob")
greeting()

lst=[0,3,8,4,5]
def swap(lst):
    temp=lst[0]
    lst[0]=lst[len(lst)-1]
    lst[len(lst)-1]=temp
    print(lst)

swap(lst)

demo="Bob's email address is"
email='bob@gmail.com'
my_string=demo+" "+email
print(my_string)

for c in demo:
    print (c)
first_char=email[0]
last_char=email[-1]
print(last_char)

if "gmail" in email:
    print("has a gmail address")

#string slicing
domain=email[4:]
print(domain)
username=email[:3]
print(username)
