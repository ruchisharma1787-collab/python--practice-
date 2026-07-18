# a = int(input("enter first no.:"))
# b = int(input("enter sec no. "))
# sum = a+b 
# print(sum )
# diff = a-b
# print(diff)
# multi = a*b 
# print(multi)
# div = a/b 
# print(div)

# num = int(input("enter side:"))
# square = num*num
# print(square)

# a = int(input("enter side:"))
# print("cube:", a*a*a)

# celsius = int(input("enter temperature:"))
# fahrenhit = (celsius*9/5)+32 
# print(fahrenhit)

# a = 20 
# b =20
# a==b 
# print(a==b )

# a = 20 
# b = 40 
# print (a>b)
# print(a<b )

# a = 20 
# b = 20  
# print ( a is b )

# a = 100 
# print (100>a )

# a = int ( input("enter no. "))
# if (a>0):
#     print("positive:", a )
# else :
#     print("negative:", a )


# a = int(input("enter no . ") )
# if ( a % 2 == 0):
#     print("even no. ")
# else:
#     print("odd")

# a = int(input("enter first no. "))
# b = int(input(" enter sec no. "))
# if (a>b):
#     print("a is largest .")
# elif(b>a):
#     print("b is largest ")
# else :
#     print (" equal")

# marks = int (input("enter marks :"))
# if ( marks >=90):
#     print ("grade A ")
# elif(marks >=75 and marks<=89 ):
#     print("grade B ")
# elif(marks>=50 and marks<=74):
#     print(" grade c ")
# else :
#     print(" Fail")

# light = input("enter light colour:")
# if (light == "red"):
#     print("Stop")
# elif ( light == "yellow"):
#     print("Wait")
# else:
#     print("Go ")

# age = int(input(" enter age :"))
# marks = int (input(" enter marks :"))
# if (age>18 and marks>60):
#     print("satisfied")
# else:
#     print("not satisfied ")

# num = int(input("enter no. "))
# if (num>10 and num<50):
#     print(" no . is between 10 and 50 ")
# else:
#     print (" not present ")

# username = "admin"
# password = 1234

# user =input("enter username")
# pas = int(input(" enter password"))
# if(user == username and pas == password):
#     print(" Login Successful ")
# else:
#     print(" invalid login ")

# year = int (input(" enter year "))
# if (year%400 ==0): 
#     print(" leap year")
# elif(year%100 == 0):
#     print(" not leap year ")
# elif(year%4 ==0 ):
#     print(" leap year")
# else:
#     print(" not leap year")

# num = int(input("enter no. :"))
# if (num % 2 ==0 and num % 3 == 0 ):
#     print(" no. is divisible by 2 and 3 both . ")
# else:
#     print("no is not divisible by 2 and 3")

# for i in range( 1 , 11 ):
#     print (i)

# for i in range(10 ,0 ,-1 ):
#     print(i)

# n = int (input(" enter no. :"))
# for i in range( 1 , n+1 ):
#     print (i)

# n = int (input("enter no. "))
# total = 0
# for i in range (1, n+1):
#     total = total +i 
#     print (total  )

# n = int(input("enter no "))
# for i in range( 1 , n+1):
#     if (i%2==0):
#         print("even no." , i )

# n = int (input(" enter no . "))
# for i in range(1 , 11 ):
#     print(n * i )

# n = int (input("enter no . "))
# for i in range (1 , n   ):
#     for j in range(1 , i+1 ):
#         print( "*" , end = " ")
#     print()
    
# n = int(input("enter no. "))
# for i in range (n ,0 ,-1):
#     for j in range (1 , i+1 ):
#         print("*" , end=" ")
#     print()
 
# n = int(input("enter no. "))
# for i in range(1, n+1):
#     for j in range(1, i+1):
#         print(j , end=" ")
#     print()




# n = int(input("enter no. "))
# for i in range(1 , n+1):
#     for j in range(1 , i+1):
#         print(chr(j+64) , end=" ")
#     print()

# for i in "Python":
#     print(i)

# def fun():
#     print("Hello, World!")
# fun()

# def square(num):
#     sq =  num * num
#     return sq 
# print(square(3))

# def add(a,b):
#     return a+b
# print(add(3,9))

# def even_odd(n):
#     if n%2 == 0:
#         return "even"
#     else:
#         return "odd"

# def largest(a, b ):
#     if a>b :
#         return a 
#     else:
#         return b 
# print(largest(39 , 69))

# def area(l , b):
#     return l*b 
# print(area(8,9))

# def cube(n):
#     return n*n*n
# print(cube(6))

# def num(n):
#     for i in range(1 , n+1):
#         print(i)

# num(10)

# def factorial(n):
#     fact = 1
#     for i in range(1 , n+1):
#         fact = fact * i 
#     return fact
# print(factorial(5))

# def num(n):
#     if n >0:
#         print("positive")
#     elif n<0:
#         print("negative")
#     else:
#         print("zero")
# num(int(input("enter no. ")))

# def prime(n):
#     for i in range(2 , n):
#         if n% i == 0:
#             return "not prime"
#     return "prime"
# print(prime(int(input("enter no. "))))

# def rev_str(s):
#     return s[::-1]

# print(rev_str(input("enter string: ")))

# def vowel_count(s):
#     count = 0
#     vowels = "aeiouAEIOU"
#     for ch in s:
#         if ch in vowels:
#             count+=1
#             return count
# print(vowel_count(input("enter string:")))

# def palindrome(s):
#     str = s[::-1]
#     if s == str:
#         return "palindrome"
#     else:
#         return "not palindrome"
# print(palindrome(input("enter string:")))

# def len_str(s):
#     count = 0 
#     for char in s :
#         count = count +1 
#     return count
# print(len_str(input("enter string:")))

# def greet(name = "user"):
#     print("hello " + name)

# greet()
# greet("ruchi ")

# def add(a, b):
#     return a+b 

# print(add(b=3 , a= 5))
# print(add(6,8))


# def total(*num):
#     return sum(num)
# print(total(1,3,5,6,8,9))


# def calc(a,b):
#     add = a+b
#     subtract = a-b 
#     multi = a*b
#     division = a/b 
#     return add , subtract , multi , division

# x = int(input("enter x:"))
# y = int(input("enter y:"))
# print(calc(x,y))

# def anagram(s1 , s2):
#     s1 = sorted(s1)
#     s2 = sorted(s2)
#     if s1 == s2:
#         return "anagram"
#     else:
#         return "not anagram"
    
# str1 = input("enter 1 str")
# str2 = input("enter 2 str")
# print(anagram(str1 , str2))
     
# def string(s):
#     for ch in s :
#         str1 = ch.isupper()
#         str2 = ch.islower()
#         str3 = ch.isdigit()
#         return str1 , str2 , str3 
    
# print(string(input("enter string ")))


# def forLoop(low , high):
#     sum = 0 
#     for i in range(low , high+1):
#         sum += i
#     print(sum)

# a = 1
# b =9
# forLoop(a,b)

# def f(n):
#     if n == 0 :
#         return 0 
#     elif n ==1 :
#         return 1
#     else:
#         return f(n-1) + f(n-2) 
#         print(f(n))
# print(f(10))
       

