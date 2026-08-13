# Topic: List comprehension problems
# 20.	Print "Even" or "Odd" for numbers 1–10 using list comprehension.
L=[(i,'even') if i%2==0 else (i,'odd') for i in range(1,11)]
print(L)

# 21.	Find the length of each word in ["Ajay","Python","Django"].
n=["Ajay","Python","Django"]
l=[(x,len(x)) for x in n]
print(l)

# 22.	Extract file extensions from ["data.csv","report.pdf","image.png"].
n=["data.csv","report.pdf","image.png"]
l=[(x.split('.')) for x in n]
print(l)

# 23.	Create a dictionary where keys are numbers 1–5 and values are their squares.
d={}
for x in range(1,6):
    d[x]=x**2
print(d)

# 24.	Map characters of "ABC" to their ASCII values using dictionary comprehension.
s='ABC'
d={x:ord(x) for x in s}
print(d)

# 25.	Combine ['a','b','c'] and [1,2,3] into a dictionary using comprehension.
s=['a','b','c']
t=[1,2,3]
d={x:y for x,y in zip(s,t)}
print(d)

# 26.	Generate all prime numbers between 1 and 100 using list comprehension.
l=[n for n in range(2, 101) if all(n % i != 0 for i in range(2, int(n**0.5) + 1)) ]
print(l)

# 27.	Create all possible pairs (x, y) from [1,2,3] and [3,1,4] where x ≠ y.
a=[1,2,3]
b=[3,1,4]
l=[(x,y) for x in a for y in b if x!=y]
print(l)
# for x in a:
#     for y in b:
#         if x!=y :
#             print(x,y)

# 28.	Generate palindrome numbers between 1 and 100.
l=[x for x in range(1,100) if str(x)==str(x)[::-1]]
print(l)

# 29.	Add elements from two lists [1,2,3] and [10,20,30] using list comprehension.
a=[1,2,3]
b=[10,20,30]
l=[(x+y) for x,y in zip(a,b)]
print(l)

# 30.	Extract all student names from [{'name':'Ajay','marks':80},
# {'name':'Riya','marks':90}].
s=[{'name':'Ajay','marks':80},{'name':'Riya','marks':90}]
l=[]
for x in s:
    l.append(x['name'])
print(l)

# 31.	Generate all palindromic numbers between 1 and 1000.
l=[x for x in range(1,1000) if str(x)==str(x)[::-1]]
print(l)

# 32.	Get all words starting with 'a' from ['apple','ant','banana','ball'].
r=['apple','ant','banana','ball']
for x in r:
    if x[0]=='a':
        print(x)

# 33.	Generate numbers between 1 and 20 that are divisible by 2 or 3.
l=[x for x in range(1,20) if x%2==0 and x%3==0]
print(l)

# 34.	Generate all coordinate pairs [x, y] where x and y range from 0 to 2.
l=[(x,y)for x in range(0,2+1) for y in range(0,2+1) if x!=y]
print(l)
