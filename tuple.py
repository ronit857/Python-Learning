#tuples
"""1.Tuples are ordered (indexing)
2.Tuples can have duplicacy.
3.Are heterogenous
4.Are immutable"""

# t=() #empty tuple
t=(1,2,3,4,5)

# direct loop
for i in t:
    print(i)

# index loop    
for i in range(len(t)):
    print(i,t[i])

t=(1,2,3,4,5)
for index , value in enumerate(t):
    print(index,value)


t=(1,2,3,4,5)
print(t[2])
print(t[1:4]) 


"""methods in tuples
1.count()
2.index()"""

t=(1,2,3,2,2,2,3,4,5,4,3)
print(t.count(2))
print(t.count(3))
print(t.index(1))
print(t.index(2)) # first occurence of 2."""

t=(1,2,3,2,2,2,3,4,5,4,3)
print(3 in t)
print(9 in t) #membership operator


#tuple unpacking  (isme values ke liye variables 
# banana hota h variable me alag alag ho jati hai )
t=(1,2,3,4,5)
a,b,c,d,e=t
print(a)
print(b)
print(c)
print(d)
print(e)

#packing
"""a=1,2,"""
    
#star expression(*)    
t=(1,2,3,4,5,6,7)
a,*b , c=t
print(a)
print(b)
print(c) #middle value extractions
    



