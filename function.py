# def greet():
#     print("Hello")
# greet()


# def greet(name):
#     print("hello",name)
# greet("shamna")

# def add(a,b):
#     return a+b
# result=add(4,9)
# print(result)


# def square(n):
#     return n*n
# print(square(4))
# print(square(8))


# def add(a,b):
#     return a+b
# def result():
#     value=add(3,9)
#     print(value)
# result()


# def greet(name="guest"):
#     print("hello",name)
# greet()
# greet("shaman")



# def total(*numbers):
#     print(sum(numbers))
# total(2,3,4)
# total(4,5,7,8,4.32)


# def student(**data):
#     print(data)
# student(name="ali",age=22)



# ------------------------Real Logics----------------------
# def check(num):
#     if num%2==0:
#         print("even")
#     else:
#         print("odd")
# check(6)


# def add(a,b):
#     return a+b
# def sub(a,b):
#     return a-b
# print(add(8,7))
# print(sub(8,7))


# def square(n):
#     return n*n
# for i in range(1,6):
#     print(square(i))


# square=lambda x: x*x
# print(square(5))             #Lambda function


# def check(num):
#     if num%2==0:
#         print("even")
#     else:                      #Even or Odd
#         print("odd")
# check(7)


# def add(a,b):
#     return a+b
# def sub(a,b):                   # calculator
#     return a-b
# print(sub(3,8))
# print(add(3,8))
    
    
# def square(n):
#     return n*n                 #Using Function in Loop
# for i in range(1,6):
#     print(square(i))


# def greet():
#     print("Hello World")          #Create a function that prints Hello World
# greet()


# def greet(name):
#     print("hello",name)           #Create a function to print your name
# greet("manu")

# def add(a,b):
#     return a+b                    #Create a function to add two numbers
# print(add(3,6))


# def mul(a,b):
#     return a*b                    #Create a function to multiply two numbers
# print(mul(3,8))


# def check(*n):
#   for x in n:
#     if x%2==0:
#         print(x,"even")           #Create a function to check even or odd
#     else:
#         print(x,"odd")
# check(2,3,4,56,7,9)

# def square(n):
#     return n*n                    #Create a function to print square of a number
# print(square(7))

# def cube(n):
#     return n*n*n                  #Create a function to print cube of a number
# print(cube(4))


# def num(x):
#     return x                       #Create a function that prints numbers 1 to 10
# for i in range(1,10):
#     print(num(i))

# def sum(n):
#      total=0
#      for i in range(1,n+1):         #Create a function that prints sum of numbers from 1 to n
#         total+=i
#      print(total)
# sum(8)

# def sum(n):
#     total=0
#     for i in range(1,n+1):
#      total+=i
#     print(total)
# sum(7)


# def factorial(n):
#     fact=1
#     for i in range(1,n+1):            #create a function that prints factorial of a number
#         fact=fact*i
#     print(fact)
# factorial(5)

# def rev(num):
#     print(int(str(num)[::-1]))
# rev(5678)

# def rev(num):
#     reverse=0
#     while num>0:
#         digit=num%10
#         reverse=reverse*10 +digit             #Function to reverse a number
#         num=num//10
#     print(reverse)
# rev(4567)
    
    
# def num(n):
#     count=0
#     while n>0:
#         digit=n%10   # take last digit
#         count+=1                                    #Function to count digits in number
#         n=n//10      # remove last digit
#     print(count)
# num(843267)


# def num(n):
#     original=n
#     reverse=0
#     while n>0:
#         digit=n%10
#         reverse=reverse*10 + digit                 #Function to check palindrome number
#         n=n//10
#     if original==reverse:
#       print("its an palindrome")
#     else:
#       print('not an palindrome')
# num(45654)


# def large(num):
#     largest=num[0]
#         if i>largest:                               #Function to find largest of three numbers
#             largest=i
#     print(largest)
# large([4,5,6,7])


# def mult(num):
#     mul=1
#     for i in range(1,11):                         #Function to print multiplication table
#         mul=num*i
#         print(num ,"*" ,i, "=", mul)
# mult(7)
 
 
# def count_vowel():
#     count=0
#     vowels="aeiouAEIOU"
#     text="esdxfghcvjnbkeimnio"                     #Function to count vowels in a string
#     for i in text:
#         if i in vowels:
#             count+=1   
#     print(count) 
# count_vowel() 

# def duplicate(num):
#     unique=[]
#     for x in num:                                   #Function to remove duplicates from list
#         if x not in unique:
#             unique.append(x)
#     print(unique)
# duplicate([1,2,2,3,4,5,5,6])

# def sum(num):
#     total=0
#     for x in num:                                  #Function to find sum of list elements
#         total+=x
#     print(total)
# sum([1,2,3,4,9])

# def check(num):
#     if num<=1:
#         print("not a prime number")
#         return
#     for i in range(2,num):                        #Function to check prime number
#         if num%i==0:
#             print("not an prime")
#             return
#     print("its an prime number")
# check(9)

# def maximum(num):
#     max=num[0]
#     for x in num:
#         if x>max:                                 #Function to return maximum number in list
#             max=x
#     return max
# print(maximum([1,2,3,4,56,6,7]))