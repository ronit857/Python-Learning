def hello(name,age):
    print(F"your name is {name} and your age is {age}")
hello(age=22,name ="ronit")

def pallindrome(str):
    rev=""
    for i in range(len(str)-1,-1,-1):
        rev = rev +str[i]
    if rev == str:
        print("pallindrome")
    else:
        print("not a pallindrome")


pallindrome("naman")

def hello():
    print("hello how are you")

hello()

def hello():
    return "how are you"
print(hello())



n = input("tell me the name ya number:-")
rev=""
for i in range(len(n)-1,-1,-1):
    rev = rev+ n[i]
if  rev == n:
    print("pallindrome")
else:
    print("not a pallindrome")