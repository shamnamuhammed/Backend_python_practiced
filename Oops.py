# class student:
#     def __init__(self,name):
#       self.name=name
# s1=student("shamna")
# print(s1.name)

# class Person:
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
# s1=Person()
# print(s1.name)


# class Car:
#    def __init__(self,brand,model):
#        self.brand=brand
#        self.model=model
# s1=Car("Maruthi","Alto") 
# print(s1.brand)
# print(s1.model)


# class Student:
#     def __init__(self,name,cource,mark):              #Create a class Student with method to print student details.
#         self.name=name
#         self.cource=cource
#         self.mark=mark
#     def display(self):
#         print("Name:",self.name)
#         print("Cource:",self.cource)
#         print("Marks:",self.mark)
# s1=Student("john","Bsc ",76)
# s1.display()



# class Rectangle:
#     def __init__(self,length,breadth):                     #Create a class Rectangle with method to calculate area.
#         self.length=length                      
#         self.breadth=breadth
#     def area(self):
#        return self.length*self.breadth
# s=Rectangle(45,67)
# print(s.length)
# print(s.breadth)
# print(s.area())


# class circle:
#     def __init__(self,radius):                     #Create a class Circle to calculate area.
#         self.radius=radius
#     def area(self):
#         return 3.14*(self.radius*self.radius)
# s=circle(6)
# print(s.area())


# class calculator:
#     def __init__(self,x,y):
#         self.x=x
#         self.y=y
#     def add(self):
#         return self.x + self.y                    #Create class Calculator with methods add, subtract, multiply.
#     def sub(self):
#         return self.x - self.y
#     def mult(self):
#         return self.x * self.y
# s1=calculator(9,4)
# print(s1.add())
# print(s1.sub())
# print(s1.mult())


# =============================Encapsulation===========================================


# class Bank:
#     def __init__(self):
#         self.__balance=1000    #private variable
#     def show_balance(self):
#         return self.__balance
    
# b=Bank()
# print(b.show_balance())


# class Bank:
#     def __init__(self,balance):
#         self.__balance=balance                   #Create getter method to access private variable.
#     def get_balance(self):
#         return self.__balance
# b=Bank(4567)
# print(b.get_balance())


# class Bank:
#     def __init__(self,balance):
#         self.__balance=balance
        
#     def set_balance(self,amount):                    #Create setter method to update balance.
#         self.__balance=amount    
#     def get_balance(self):
#         return  self.__balance
# s=Bank(3456)
# s.set_balance(1000)
# print(s.get_balance())


# class Bank:
#     def __init__(self,balance):
#         self.__balance=balance    #pivate variable
#     def get_balance(self):       #getter method
#         return self.__balance
#     def set_balance(self,amount):     #setter with validation  method
#         if amount>=0:
#             self.__balance=amount
#         else:
#             print("invalid balance")
# b=Bank(5000)
# b.set_balance(7000)   #correct way to modify
# print(b.get_balance())


# ===========================Inhertance==================================


# class Animal:
#     def speak(self):
#         print("Animal speaks")
# class Dog(Animal):
#     pass
# d=Dog()
# d.speak()


# type 1-------------------------
# class A:
#     pass
# class b(A):
#     pass
# d=A()
# print()


# type2-------------------------
# class A:
#     pass
# class B:
#     pass
# class C(A,B):
#     pass


# type3----------------------------
# class A:
#     pass
# class B(A):
#     pass
# class C(B):
#     pass


# type4-----------------------------
# class A:
#     pass
# class B(A):
#     pass
# class c(A):
#     pass


# type5------------------------------
# class A:
#     pass
# class B(A):
#     pass
# class C (A):
#     pass
# class D(B,C):
#     pass



# class Animal:
#     def speak(self):
#         print("Animal Speaks")
# class Dog(Animal):
#     def bark(self):
#         print("Dog Bark")
# A=Dog()
# A.speak()
# A.bark()

# class Vehicle:
#     def Model(self):
#         print("new")
# class Car(Vehicle):
#     def premodel(self):
#         print("Pre")
# a=Car()
# a.premodel()
# a.Model()

# class Animal:
#     def speak(self):
#         print("Animal Speak")         1
# class Dog(Animal):
#     def bark(self):
#         print("Dog Barks")
# A=Dog()
# A.bark()
# A.speak()


# class Father:
#     def skills(self):
#         print("Gardening")             2
# class Mother:
#     def talent(self):
#         print("Cooking")
# class Child(Father,Mother):
#     pass
# c=Child()
# c.skills()
# c.talent()


class Animal:
    def eat(self):
        print("Animal eats")
class Dog(Animal):
    def bark