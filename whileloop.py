# a=1
# while a<=30:
#     print(a)
#     a= a+1


a =int(input("tell your number"))
while a>0:
    print(a%10)
    a = a//10

a =int(input("tell your number"))
rev =0 
while a>0:
    rev = rev*10+a%10
    a = a//10
print(rev)

# n = int(input("tell me your number"))
# copy=n
# rev=0

# while n>0:
#     rev = rev*10+n%10
#     n = n//10
# if copy == rev :
#     print("pallindromic number")
# else:
#     print("not a pallindromic number")

# import random

# num = random.randint(1,10)
# tries=0
# while True:
    
#     guess= int(input("tell me your guess number between 1 and 10:-"))
#     if num == guess:
#          tries+=1
#          print(f"you are right and you tries{tries}times")
#          break
#     elif num < guess:
#         tries+=1
#         print("go to little lower")
#     elif num >guess:
#         tries+=1
#         print("go to little higher")

#     else:
#         tries+=1
#         print("sorry you are wrong")

# import random

# num = random.randint(1, 100)
# tries = 0
# max_try = 5

# while tries < max_try:
#     guess = int(input("Guess a number between 1 and 100 (max 5 tries): "))
#     tries += 1

#     if guess == num:
#         print(f"You are right! You took {tries} tries.")
#         break
#     elif guess < num:
#         print("Go a little higher")
#     else:
#         print("Go a little lower")
# else:
#     print(f"You are out of tries. The number was {num}")