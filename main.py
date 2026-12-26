# print("hello youtube we are learning python")

# sher= "my Father is hero"
# print(sher)

# SheryainsSchool = "students"# pascal case

# sheryiansSchool = "students" # camel case

# sheryiansschool = "students" # snake case


# a= 12
# print(type(a))

# a = int(input("tell me your number"))
# print(a)

# age = int(input("tell me your age:"))
# print(age)

# a=5
# b=32

# print(a+b)
# print(a-b)
# print(a*b)
# print(a**b)
# print(b/a)
# print(b//a)
# print(32%5)

# a=20
# print(a+20)

# print(True and bool(0))

# #if else

# a=13
# if a>10:
#     print("i will do task a")

# else:
#     print("i will do task b")

# money = int(input("please provide me the money:-"))

# if money ==10:
#     print("i will purchase a samosa")
# elif money ==20:
#     print("i will purchase a cone")
# else:
#     print("i will purchase samosa and soft drink ")


# num = int(input("tell me the first number:-"))
# num1 = int(input("tell me the second number:-"))

# if num >num1 :
#     print(f"{num}is greater than {num1}")
# elif num1>num:
#     print(f"{num1}is greater than {num}")
# else:
#     print(f"{num1}is greater than {num}")

# gender = input("please tell me your gender as character (m or f):-")

# if gender =="m"or gender == "M":
#     print("good morning sir")

# elif gender =="f"or gender == "F":
#     print("good morning mam")

# else:
#     print("unidentified gender")
# number = int(input("please tell me the number :-"))

# if number%2==0:
#     print("this is a even number")
# else:
#     print("this is a odd number")

# name = input("tell me your name :-")
# age =int(input("tell me your age:-"))

# if age >18 or age ==18 :
#     print(f"hello {name} you valid voter")
# else:
#     print(f"hello {name} you not valid voter")


# name = input("tell me your name:-")
# age = int(input("tell me your age:-"))

# if age>=18:
#     print(f"{name} you can valid voter")

# else:
#     left = 18-age
#     print(f"{name} you can voter after{left} year")

# year = int(input("tell me your  year"))
# if year %100==0 and year%400 == 0:
#     print("its a leap year")

# elif (year%4==0 and year%100!=0) or year%400==0:
#     print("its a leap year")
# else:
#     print("its a normal year")


t = int(input("please tell me temperature:-"))

if t<0:
    print("freezing cold")
elif t>=0 and t<10:
    print("very cold")
elif t>=10 and t<20:
    print("cold")

elif t>=20 and t<30:
    print("pleasant")

elif t>=30 and t<40:
    print("hot")
else:
    print("very hot")