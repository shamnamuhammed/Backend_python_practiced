# try:
#     num=4
#     result=num/0
#     print(result)
# except ZeroDivisionError:
#     print("error occured")
# else:
#     print("can be executed")
# finally:
#     print("execution finished")    

# try:
#     num=int(input("enter number"))
#     if num<0:
#      print("not valid number")
#     else:
#      print("its an valid number")
# except ValueError:
#     print("error occured : please enter valid number")
# finally:
#     print("execution finished")

# try:
#     num=int(input("Enter a number"))
#     print("you entered :",num)
# except:
#     print("Please enter valid number")
# else:
#     print("You entered valid number")
# finally:
#     print("execution finished")


# =======================================Closure=========================

# def outer(x):
#     def inner(y):
#         return x+y
#     return inner
# add=outer(5)
# print(add(6))



# def outer(x):
#     def inner(y):
#         return x*y
#     return inner
# mult=outer(7)
# print(mult(2))


# def outer(n):
#     def inner(x):
#         return n+x
#     return inner
# add=outer(10)
# print(add(5))


# def outer(x):
#     def inner(n):
#         return n*x
#     return inner
# mult=outer(8)
# print(mult(3))


# def outer(name):
#     def inner(greet):
#         return greet + name
#     return inner
# greeting= outer("shamna")
# print(greeting("Hello "))

# def square(x):
#     def inner(y):
#         return x**y                           #Create closure that calculates power.
#     return inner
# power=square(2)
# print(power(3))


# def prefix(name):
#     def inner(pre):
#         print(pre , name)                    #Create closure that adds prefix to words.
#     return inner
# full_name=prefix("Manu")
# full_name("Mr .")

# def counter():
#     count=0
#     def inner():
#         nonlocal count
#         count+=1
#         print(count)
#     return inner
# c=counter()
# c()
# c()
# c()


# def summation():
#     sum=0
#     def inner(i):
#         nonlocal sum
#         sum+=i
#         print(sum)
#     return inner
# s=summation()
# s(3)
# s(5)
# s(6)


# =====================================NameSpace============================================
# x=10
# def func():
#     print(x)                       #Create a global variable and print it inside a function.
# func()


# def fun():
#     x=2                           #Create a local variable inside a function and print it.
#     print(x)
# fun()

# def func():
#     x=3                              #Try printing a local variable outside the function and observe the error.
# func()
# print(x)


# y=10
# def func():
#     x=20                      #Create a program that shows difference between global and local variable.
#     print(x)
# func()
# print(y)


#  x=10
# def func():
#     x=20                      #Create two variables with same name (global and local) and print both.
# func()
# print(x)


# def func():
#     x=234
#     print(type(x))             #Print a built-in function name.
# func()

# x=10
# def func():
#     global x
#     x=13
#     print(x)                  #Create global variable x = 10 and change it using global.
# func()
# print(x)


# x=20
# def func():                   #Print a variable from inside a function without defining it locally.
#     print(x)
# func()

# def func():                    #Create a function that defines a local variable and returns it.
#     x=10
#     return x
# num=func()
# print(num)

# def outer():
#     x = 50
#     def inner():
#         x = 100
#         print(x)
#     inner()
#     print(x)

# outer()


# def outer():
#     count = 0
#     def inner():
#         nonlocal count
#         count += 1
#         print(count)
#     return inner

# c = outer()
# c()


# def counter(x):
#     def add(y):
#         return x+y
#     return add

# inner=counter(4)
# print(inner(3))

# def counter():
#     count=0
#     def inner():
#         nonlocal count
#         count+=1
#         print(count)
#     return inner
# c=counter()
# c()
# c()
# c()
# c()