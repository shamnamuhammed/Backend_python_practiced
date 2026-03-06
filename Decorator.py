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

def my_decorator(func):
    def wrapper():
        print("function start")
        func()
        print("function finished")
    return wrapper
@my_decorator
def say_hello():
    print("Hello")
say_hello()
