# str = input("Enter a string:")
# print("the string is :", str)
# print(len(str))

# str = "ruchi" 
# print(str[0])
# print(str[-1])

# str = input("Enter a string:")
# print(str.upper())
# print(str.lower())

# str = input("Enter a string:")
# print(str[::-1])

# str = input("Enter a string:")
# reverse_str = str[::-1]
# if str == reverse_str:
#     print("The string is a palindrome.")
# else:
#     print("The string is not a palindrome.")

# str = input("Enter a string:")
# vowels = "aeiouAEIOU"
# count=0 
# for ch in str:
#     if ch in vowels:
#         count = count+1 
# print("Number of vowels in the string:", count)

# str = input("Enter a string:")
# vowels = "aeiouAEIOU"
# count=0 
# for ch in str:
#     if ch not in vowels:
#         count = count+1 
# print("Number of consonants in the string:", count)

# str = input("Enter a string:")
# for ch in str:
#     if ch.isdigit():
#         print(ch)

# str = "Hello, World!"
# for ch in str:
#     count = str.count("l")
# print("The number of occurrences of 'l' in the string is:", count)

# str = "this is a sample string"
# new_str = str.replace("sample", "my ")
# print("Original string:",new_str)

# str = "Hello, World!"
# list = str.split(",")
# print(list)

# str = input("Enter a string:")
# new_str = str.title()
# print("Capitalized string:", new_str)

# str1 = "hello"
# str2 = "world"

# if len(str1) == len(str2):
#     print("The two strings are of equal length.")
# else:
#     print("The two strings are not of equal length.")


# str = input("Enter a string:")
# mid = len(str) //2 
# first_half = str[:mid]
# second_half = str[mid:]
# print("First half of the string:", first_half)
# print("Second half of the string:", second_half)

# str = input("Enter a string:")
# new_str = " " 
# for ch in str:
#     if ch in new_str:
#         new_str += ch
# print("String with most frequent characters are ", new_str)

# str = input("Enter a string:")
# new_str = sorted(str)
# str2 =" ".join(new_str)
# print("Sorted string:", new_str)

# str = input("Enter a string:")
# new_str = "" 
# for ch in str:
#     new_str += ch +  "-"
# print("String with hyphens between characters:", new_str)

# str = "Hello, World!"
# for i in range(len(str)-1 , -1 , -1):
#     print(str[i] , end="")


# str = input("Enter a string:")
# for i in range (0 , len(str) , 2):
#     print(str[i] , end="")

# str = input("Enter a string:")
# for i in range(len(str)):
#     print (i , str[i])

# str1 = input("Enter the first string:")
# str2 = input("Enter the second string:")

# str1 = sorted(str1)
# str2 = sorted(str2)

# if str1 == str2:
#     print("The two strings are anagrams.")
# else:
#     print("The two strings are not anagrams.")

# str = " this is my program "
# words = str.split()
# longest = ""

# for i  in words:
#     if len(i) > len(longest):
#         longest = i
# print("The longest word is:", longest)

# str = " I love python "
# words = str.split()
# reverse ="" 
# for word in words:
#     word = word[::-1]
#     reverse += word + " "
# print("Reversed string:", reverse)

# a = [10,20,30,40]
# print(a[:-1])
# print(a[4:])
# print(a[::-1])

# a.pop(3)
# a.pop()
# print(a)

# a = [1,2,3,4,5]
# print(a)

# a = input("enter values to add in a list")
# list = [a]
# print (list)

# a = [1,2,3,4,5,6,7]
# b = len(a)//2
# print(a[0])
# print(a[-1])
# print(a[b])

# a = [1,2,3,4,5,6,7,8]
# count = 0
# for item in a:
#     count = count+1
# print(count )
# print(len(a))

# a = [1,2,3,4,5,6,7,8]
# sum = 0
# for i in a :
#     sum = sum +i 
# print(sum )

# a = [1,3,56,5,6,23,7,8]
# largest = 0  
# for i in a :
#     if i > largest:
#         largest = i 
# print (largest )

# a = [2,3,56,5,-1,7,-8]
# min = a[0] 
# for i in a :
#     if i < min:
#      min = i
# print (min )

# a = [1,2,3,56,5,6,7,8,10,24,45 ]
# count_even = 0 
# count_odd= 0
# for i in a :
#     if i %2 ==0:
#         count_even = count_even +1 
     
#     else:
#         count_odd += 1 
        
# print (count_odd)
# # print(count_even )


# a = [0,1,-6,8,-7,5,-8,-9]
# for i in a :
#     if i >= 0:
#         print(i , end =" ")
# for i in a :
#     if i < 0 :
#         print (i , end= " ")
 
# a = [0,1,-6,8,-7,5,-8,-9]
# rev_list = []
# for i in range(len(a)-1 , -1 , -1):
#     rev_list.append(a[i])
# print (rev_list)

 
# numbers = [12, 35, 1 ,10, 34 ]
# largest = -1
# second_largest = -1
# for i in numbers:
#     if i > largest:            
#         second_largest = largest  
#         largest = i            
#     elif i > second_largest and i != largest:
#         second_largest = i     

# print("The second largest number is:", second_largest)

# a = [1,2,1,6,4,6,7,2]
# duplicate = []
# for item in a :
#     if item not in duplicate:
#         duplicate.append(item)
# print(duplicate)

# a = [1,2,1,4,6,4,7,6,8,7,6,6]
# element = int(input("enter element:"))
# count = 0 
# for i in a :
#     if i == element :
#         count += 1  
# print (count)

# a = [1,2,1,4,6,4,7,6,8,7,6,6]
# element = int (input("enter element:"))
# for i in a:
#     if i == element:
#         print(" element exist") 

# a = [1,2,1,4,6,4,7,6,8,7,6,6]
# element = int(input("enter element:"))
# index = 0
# for i in range(len(a)):
#     if a[i] == element:
#         index = i
#         break
# print(index)

# if element in a:
#     print("index:" ,a.index(element))
# else:
#     print("element not found")


# a = [1,2,1,4,6,4,7,6,8,7,6,6]
# for i in range (len(a)):
#     if i%2 == 0:
#         print(a[i] , end =" ")

# a = [1,2,1,4,6,4,7,6,8,7,6,6] 
# for i in range (len(a)):
#     if i %2 !=0:
#         print(a[i] , end = "") 

# a = [1,2,1,4,6,4,7,6,8,7,6,6]
# new_list = []
# for i in a:
#     if i%2 == 0:
#         new_list.append(i)
# print(new_list) 


# a = [0,56, 67]
# b = [2,5,7]
# c  = a+b 
# print(c)

# a = [0,5, 8,0, 4,7]
# b = [2,5,7 ,0,4]
# for i in a :
#     for j in b :
#         if  i == j:
#            print (i , end = ",")

# a = [0,5,10, 8,0, 4 ,7]
# b = [2,5,7 ,0,4]
# element = [] 
# for i in a:
#     if i not in b:
#         element.append(i) 
# print(element)

# a = [0,5,10, 8,0, 4 ,7,0]
# new = []
# zero = []
# for i in a:
#     if i != 0:
#         new.append(i)
#     else:
#         zero.append(i)
# new_list = new +zero
# print(new_list)

# def rev_str(s):
#     for i in range(len(s)-1, -1,-1):
#         print( s[i] , end = "")

# str = input("enter string:")
# rev_str(str)

# def palindrome(s1):
#     reverse = s1[::-1] 
       
#     if reverse == s1 :
#         print("string is palindrome ")
#     else:
#         print("stirng is not palindrome") 

# str = input("enter string :")
# palindrome(str)

# def vowels(s):
#     vowel = "aeiouAEIOU"
#     count = 0
#     for ch in s:
#         if ch in vowel :
#             count += 1
#     print(count)

# str = input("enter string")
# vowels(str)

# def check_string(s):
#     count_upper = 0
#     count_lower = 0
#     count_special = 0
#     special = "@#$%^&*"
    
   
#     for i in range(len(s)):
#         char = s[i]
        
#         if char.isupper():
#             count_upper += 1
#         elif char.islower():
#             count_lower += 1
#         elif char in special:
#             count_special += 1
            
#     print(f"Upper: {count_upper}, Lower: {count_lower}, Special: {count_special}")
# user_str = input("Enter string: ")
# check_string(user_str)


# def anagram(s1 ,s2):
#     sr1 = sorted(s1)
#     sr2 = sorted(s2)
#     if sr1 ==sr2:
#         print("string is anagram")
#     else:
#         print("string is not anagram") 

# str1 = input("enter first string")
# str2 = input("enter sec string") 
# anagram(str1 , str2)
        
# def nonrepeat(s):
#     for ch in s:
#         if s.count(ch) == 1:
#             print(ch)
#             break

# str = input("enter string")
# nonrepeat(str)







    

    
 

    

    
        


 
   


   
        
   









