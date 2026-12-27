d1 = {1:10,2:20,3:30} 
d2 = {3:40,5:50,6:60}
for i in d2:
    if i in d1.keys():
        d1[i] = d1[i] + d2[i]
    else:
         d1[i] = d2[i]
print(d1)


l = [1,1,1,1,2,2,2,2,3,3,3,3,4,4,4,4,4,5,5,6,6,7,7,]
d = {}
for i in l :
    if i in d.keys():
        d[i] = d[i]+1
    else:
        d[i] = 1
print(f"frequency of elements are{d}")

a = {1:10,2:20,3:30,4:40}
b = {4:50,6:60,7:70,2:80}

for i in b:
    if i in a.keys():
        a[i] = a[i]+b[i]
    else:
        a[i]= b[i]
print(a)
l = [3,3,3,3,2,2,2,2]
d = {}
for i in l:
    if i in d:
        d[i] = d[i]+1
    else:
        d[i] = 1
for i in d.values():
    if i%2 ==0: #second condition = i%2!=0
        print("pair")
    else:
        print("not pair")

# task -1 --> create a new list but dont add 0 and repeat elements

nums = [1,2,3,0,4,4,5,0,6]
l = []
for i in nums:
    if i in l or i == 0:
        continue
    l.append(i)
print(len(l))   # LeetCode mein: return len(l)