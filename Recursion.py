# def count_down(n):
#     if n==0:
#         return
#     print(n)
#     count_down(n-1)
# count_down(5)


# def print_num(n):
#     if n==0:
#         return
#     print_num(n-1)                                 #Print numbers 1 → n
#     print(n)
# print_num(5)

# def factorial(n):
#     if n==1:
#         return 1                                     #Factorial using recursion
#     return n*factorial(n-1)
# print(factorial(8))

# def total(n):
#     if n==0:
#         return 0                                      #Sum of numbers
#     return n+ total(n-1)
# print(total(8))

# def fib(n):
#     if n<=1:
#         return n
#     return fib(n-1)+fib(n-2)
# print(fib(7))

# def num(n):
#     if n==0:
#         return 
#     num(n-1)
#     print(n)
# num(4)


# def num(n):
#     if n==0:
#         return
#     print(n)
#     num(n-1)
# num(5)


# def sum(n):
#     if n==0:
#         return 0
#     return n+sum(n-1)
# print(sum(8))


# def power(a,b):
#     if b==0:
#         return 1
#     else:
#         return a*power(a,b-1)
# print(power(2,3))

# def power(a,b):
#     if b==0:                                             #Find power of number
#         return 1
#     return a*power(a,b-1)
# print(power(4,5))

# def count(n):
#     if n==0:
#         return 0                             #Count digits of number
#     return 1 +count(n//10)
# print(count(34567))

# def reverse(n,rev=0):
#     if n==0:
#         return rev
#     rev=rev* 10+n%10                          #Reverse a number
#     return reverse(n//10,rev)
# print(reverse(2345))

# def multiple(n,i=1):
#     if i>10:
#         return
#     print(n*i)
#     multiple(n,i+1)
# multiple(5)

# def num(n):
#     if n==0:
#         return
#     num(n-1)
#     print(n)
# num(5)

# def num(n):
#     if n==0:
#         return
#     num(n-1)
#     print(n)
# num(9)


# def rev(x):
#     if x==0:
#         return
#     print(x)
#     rev(x-1)
# rev(5)

# ===========================================Lambda Function===================================================



# add=lambda x,y :x+y
# print(add(4,5))

# print((lambda a,b:a+b)(3,4))


# add=lambda x:x*x
# print(add(5))

# multiple=lambda x,y:x*y
# print(multiple(7,5))

# check=lambda x:x%2==0
# print(check(4))


# check=lambda x: "even" if x%2==0 else "odd"
# print(check(3))


# largest=lambda x,y : x if x>y else y
# print(largest(2,3))


# smallest=lambda x,y :x if x<y else y
# print(smallest(4,2))


# ================================Module===================================


# import math_functions

# print(math_functions.add(4,5))

# from math import sqrt
# print(sqrt(8))


# import math as m
# print(m.pi)

