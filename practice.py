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

# import random
# n = random.randint(1,10)
# guesses = 0
# a = -1
# while(a!=n):
#     a=int(input("enter a number :"))
#     if(a>n):
#         print("lower number please ")
#     elif(a<n):
#         print("higher number please")
#     guesses += 1

# print(f"You guess a number in {guesses} guesses")

# s = {1,5,86,4,7}

# # s.add(90)
# s.remove(5)
# print(s)

# def even(n):
#     if n %2==0:
#         print(f"number is even : {n}")
#     else:
#         print(f"number is odd : {n}")

# n = int(input("enter a number : "))
# even(n)

# l = ["Fahim","Yadgir",9.58,"Srawget"]

# i =0

# while(i<len(l)):
#     print(l[i])
#     i+=1

# n = int(input("enter a number : "))

# origanal = n

# rev = 0

# while n >0:
#     digit = n % 10
#     rev=rev*10+n%10
#     n=n//10

# if origanal == rev:
#     print(f"number is palindrom : {origanal}")
# else:
#     print(f"number is not palindrom : {n}")

# n = int(input("enter a number"))

# sum = 0 

# for i in range(1,n+1):
#     digit = n % 10
#     if n%2!=0:
#         sum = sum + digit
#     n=n//10
# print(sum)

# l = "hello i am name and i am living in address and my DOB is date"
# print(l)
# # print(l.replace("name","Fahim").replace("address","Swarget").replace("date","1-4-2026"))
# if "name" in l:
#     print("this string talk about name")

# def even_odd(num):
#     if num%2==0:
#         print(f"number is even : {num}")
#     else:
#         print(f"number is odd : {num}")

# num = int(input("enter number : "))
# print(even_odd(num))


# n = int(input("enter a number : "))

# sum = 0

# for i in range(1,n+1):
#     digit = n%10
#     if n%2==0:
#         sum = sum + digit
#     n=n // 10

# print(f"sum of all even : {sum}")

# n = input("enter number : ")

# rev = ""

# for i in n:
#     rev = i+rev
# print(rev)

# n = input("enter number : ")

# rev = n[::-1]

# print(rev)

n = input("enter a number : ")
rev = int(n[::-1])
print(rev)