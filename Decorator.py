# def my_decorator(func):
#     def wrapper():
#         print("something before")
#         func()
#         print("something after")
#     return wrapper
# @my_decorator
# def  greet():
#     print("hello")
# greet()

# def my_decorator(func):
#     def wrapper():
#         print("function start")
#         func()
#         print("function finished")
#     return wrapper
# @my_decorator
# def say_hello():
#     print("Hello")
# say_hello()


# def my_decorator(func):
#     def wrapper():
#         print("Function started")
#         func()
#         print("function ended")
#     return wrapper
# @my_decorator
# def greet():
#     print("hello")
# greet()

# def my_decorator(func):
#     def wrapper():
#         print("Welcome to Python Program")
#         func()
#     return wrapper
# @my_decorator
# def greet():
#     print("hello")
# greet()


# def my_decorator(func):
#     def wrapper(a,b):
#         print("Adding numbers...")
#         return func (a,b)
#     return wrapper
# @my_decorator
# def add(a,b):
#     return a+b
# print(add(3,8))

# def my_decorator(func):
#     def wrapper(a,b):
#         print("Arguments : ",a,b)
#         return func(a,b)                          #Create decorator that prints arguments passed to function.
#     return wrapper
# @my_decorator
# def arguments(a,b):
#     return a, b
# print(arguments(3,7))

# def my_decorator(func):
#     def wrapper(x):
#         print("Double numbers")                      #Create decorator that doubles the result of function
#         return func(x)
#     return wrapper
# def double(x):
#     return x*2
# print(double(8))

# def my_decorator(func):
#     def wrapper(num):
#         print("Check positive or negative")              #Create decorator that checks if number is positive before running function.
#         func(num)
#     return wrapper
# @my_decorator
# def check(num):
#     if num>0:
#         print("Positive")
#     else:
#         print("negative")
# check(7)


# def my_decorator(func):
#     def wrapper():
#         result=func()
#         return result.upper()               #Create a decorator that converts returned string to uppercase.
#     return wrapper
# @my_decorator
# def greet():
#     return "Shamna"
# print(greet())


# def my_decorator(func):
#     def wrapper():
#         result=func()
#         return result.lower()               #Create decorator that converts text to lowercase.
#     return wrapper
# @my_decorator
# def greet():
#     return "HELLO WORLD"
# print(greet())

# def my_decorator(func):
#     def wrapper():
#         result=func()
#         return result.title()                   #Create decorator that title cases the sentence
#     return wrapper
# @my_decorator
# def greet():
#   return "hello world" 
# print(greet()) 


# def my_decorator(func):
#     def wrapper():
#         result=func()
#         return result.capitalize()                #Create decorator that capitalizes first letter using capitalize().
#     return wrapper
# @my_decorator    
# def greet():
#     return "hello world"
# print(greet())
    

# def my_decorator(func):
#     def wrapper():
#         result=func()
#         return result.strip()                       #Create decorator that removes spaces from start and end
#     return wrapper
# @my_decorator    
# def greet():
#     return "  Hello world   "
# print(greet())



# def my_decorator(func):
#     def wrapper():
#         result=func()
#         return result[::-1]                        #Decorator that reverses the returned string
#     return wrapper
# @my_decorator
# def greet():
#     return "  Hello world   "
# print(greet())


# def rev_decorator(func):
#     def wrapper():
#         result=func()
#         return result.replace(" ","_")               #Replace spaces with underscore
#     return wrapper
# @rev_decorator
# def greet():
#     return "  Hello world   "
# print(greet())


# def my_decorator(func):
    
#     def wrapper():
#         result=func()
#         print("length", len(result))                 #Create decorator that counts number of characters in returned string.
#         return result
#     return wrapper
# @my_decorator
# def greet():
#     return "  Hello world   "
# print(greet())


# def pref_decorator(func):
#     def wrapper():
#         result=func()
#         return "Mr ." +result
#     return wrapper                               #Decorator that adds prefix
# @pref_decorator
# def greet():
#     return "Shamna"
# print(greet())



# def my_decorator(func):
#     def wrapper():
#         result=func()
#         return  result + " Muhammed"               #Create decorator that adds suffix to string.
#     return wrapper
# @my_decorator
# def greet():
#     return "Shamna"
# print(greet())



# def my_decorator(func):
#     def wrapper():
#         result=func()
#         vowel="aeiouAEIOU"
#         if vowel in result:
#          return result.replace(vowel,"")
#     return wrapper
# @my_decorator
# def greet():
#     return "Shamna"
# print(greet())