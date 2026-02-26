# a = int(input("Enter a number : "))
# b = int(input("Enter a number : "))
# c = int(input("Enter a number : "))
# if(a>b and a>c):
#     print(f"A is greatest : {a}")
# elif(b>a and b>c):
#     print(f"B is greatest : {b}")
# else:
#     print(f"C is greatest : {c}")

# def table(n):
#     for i in range(1,11):
#         print(f"{n}X{n} = {i*n}")
#     return f"the {n} table is print"
# n = int(input("Enter a number "))
# print(table(n))

# def even_odd(n):
#     if(n/2==0):
#         print(f"Number is even : {n}")
#     else:
#         print(f"Number is odd : {n}")
#     return f"Check number is even or odd"
# n = int(input("Enter a number "))
# print(even_odd(n))

# l = ["fahim","Yadgir",101,263,9.88]
# for i in l:
#     print(i)

# l = ["fahim","Yadgir",101,263,9.88]
# i = 0
# while(i<len(l)):
#     print(l[i])
#     i+=1

# l = "The first name is fname and and last name is lname"
# print(l.replace("fname","fahim").replace("lname","Yadgir"))
# print(l)

# l = [84,95,62,15,84,36,97,52,25]
# l.sort()
# print(l.count(84))
# print(l)

import random
n = random.randint(1,10)
guesses = 0
a = -1
while(a!=n):
    a=int(input("enter a number :"))
    if(a>n):
        print("lower number please ")
    elif(a<n):
        print("higher number please")
    guesses += 1

print(f"You guess a number in {guesses} guesses")