# for i in  range(21):
#     print(i)
# for i in range(20,51):
#      print(i)
# for i in range(16,0,-1):
#     print(i)

# for i in range(-5,-16,-1):
#     print(i)

# for i in range(5,51,5):
#     print(i)

# n = int(input("which table you want:-"))
# for i in range(n,n*10+1,n):
#     print(i)

# a = "sheryians teachers industry things"
# print(len(a))

# for i in range(len(a)):
#     print(a[i])

# for i in range(1,21):
#     if i ==15:
#         break
#     else:
#         print(i)

# for i in range(1,20):
#     if i == 15:
#         continue
#     else:
#         print(i)

# n = int(input("please tell me the number:-"))

# for i in range(n):
#     print("hello")
# n = int(input("please tell your number:-"))
# for i in range(1,n+1):
#     print(i)

# n = int(input("please tell me number:-"))
# for i in range(n,0,-1):
#     print(i)


# n = int(input("please tell ne the number:-"))
# for i in range(1,11):
#     print(f"{n}*{i}={n*i}")


# n = int(input("tell me the number:-"))
# sum=0
# for i in range(1,n+1):
#     sum = sum +i
# print(sum)
# n = int(input("tell me the factorial number:-"))

# factorial=1
# for i in range(1,n+1):
#     factorial= factorial*i
# print(factorial)


# n = int(input("tell me your number"))
# even =0
# odd=0
# for i in range(1,n+1):
#     if i%2==0:
#         even = even+i
#     else:
#         odd = odd+i
# print(f"the sum of even and odd number are{even},{odd}")

# n = int(input("tell me the number:-"))

# for i in range(1,n+1):
#     if n%i==0:
#         print(i)

# n = int(input("tell me your number:-"))
# sum =0
# for i in range (1,n):
#     if n%i==0:
#         sum =sum +i
# print(sum)
# if sum ==n:
#     print("your number is perfect number")
# else:
#     print("your number is not a perfect number")

# n = int(input("check your number is prime or not:-"))
# count=0
# for i in range(1,n+1):
#     if n%i==0:
#         count =count+1
# if count==2:
#     print("your number is prime")
# else:
#     print("your number is not prime")

# a ="sheryians"
# for i in range(len(a)-1,-1,-1):
#     print(a[i])

a =input("tell me your name or number:-")
b=""
for i in range(len(a)-1,-1,-1):
    b= b+ a[i]

if b==a:
    print(" your string is pallindrome")
else:
    print("your string is not pallindrome")


# a = "asasfddfasa154528412@##$%^&^%$"
# dig=0
# char=0
# spchr=0
# for i in a:
#     if i.isdigit():
#         dig+=1
#     elif i.isalpha():
#         char+=1
#     else:
#         spchr+=1
# print(f"your digit is {dig}\n and character are {char}\n and special character {spchr}")


