a =[1,2,3,4,56,6]

# print(a[1])

# 1st method of list
for i in range(len(a)):
    print(a[i])

#2ndmethod of method to directly way to acces values

for i in a:
    print(i)

l = [1,2,3,4,5,5,5]
l.append(6)
l.insert(2,8)
l.extend([23,34,35])
l.remove(2)
num= l.pop(5)
count=l.count(5)
l.sort()
l.reverse()
copy_num= l.copy()
l.clear()
print(l)
print(num)
print(count)
print(copy_num)

l = [1,2,3,4,5]
l[0]=20
print(l)
 

l =[-45,67,12,-68,-69,34]
print("positive elements are")
for i in l:
    if i >=0:
        print(i)
print("negative elements are")

for i in l:
    if i<0:
        print(i)

l =[1,2,3,4]

sum=0
for i in l:
    sum = sum+i
print(sum/len(l))

l = [12,23,445,66,77,7,54,33,34]

largest=l[0]
index=0
for i in range(len(l)):
    if l[i]>largest:
        largest =l[i]
        index=i
print(f"the largest number is {largest} at index {index}")


l= [12,16,13,19,17]

largest = float('-inf')
sec_largest = float('-inf')
for i in l:
    if i>largest:
        sec_largest=largest
        largest=i
    elif i>sec_largest and i!=largest:
        sec_largest=i

print(sec_largest,largest)

l = [12,14,15,16]
for i in range(len(l)-1):
   if l[i]<=l[i+1]:
        continue
   else:
        print("your list is not sorted")
        break
else:
    print("your list is sorted")