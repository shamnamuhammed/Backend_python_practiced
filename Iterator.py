# num=[1,2,3,4,5]
# it=iter(num)
# print(next(it))
# print(next(it))                     #Create a list and iterate through it using iter() and next().
# print(next(it))
# print(next(it))



# text="Python" 
# it=iter(text)
# print(next(it))                        #Convert a string into an iterator and print characters using next().
# print(next(it))  
# print(next(it))  


# tup=(1,2,3,4,5)
# it=iter(tup)
# print(next(it))
# print(next(it))                       #Create an iterator for a tuple and print elements one by one.
# print(next(it))
# print(next(it))
# print(next(it))


# num=[1,2,4,5,3,6,7]
# it=iter(num)
                                        #Write a program that prints numbers from a list using an iterator inside a loop     
# for x in num:
#  print(x)


# collection={
#     "name": "shamna",
#     "age":23,
#     "cource":"Bsc Pysics"                            #Iterator for dictionary keys
# }

# it=iter(collection)
# for key in it:
#     print(key)



# collection={
#     "name": "shamna",
#     "age":23,
#     "cource":"Bsc Pysics"                          #Iterator for dictionary values
# }

# it=iter(collection.values())
# for value in it:
#     print(value)



# r=iter(range(5))
# print(next(r))                                   #Use next() to manually iterate through a range iterator.
# print(next(r))
# print(next(r))


# num=[1,2]
# it=iter(num)
# try:
#     while True:
#         print(next(it))                         #Handle StopIteration
        
# except StopIteration:
#     print("iteration finished")


# class Counter:
    
#     def __init__(self):
#         self.num = 1
        
#     def __iter__(self):
#         return self
    
#     def __next__(self):                              #Iterator printing 1 → 5
#         if self.num <= 5:
#             value = self.num
#             self.num += 1
#             return value
#         else:
#             raise StopIteration

# c = Counter()

# for x in c:
#     print(x)


# class EvenNumbers:
    
#     def __init__(self):
#         self.num = 2
        
#     def __iter__(self):
#         return self
    
#     def __next__(self):                  #Even numbers up to 20
#         if self.num <= 20:
#             value = self.num
#             self.num += 2
#             return value
#         else:
#             raise StopIteration

# for x in EvenNumbers():
#     print(x)



# class Countdown:
    
#     def __init__(self):
#         self.num = 10
        
#     def __iter__(self):
#         return self
    
#     def __next__(self):                     #Countdown iterator
#         if self.num >= 1:
#             value = self.num
#             self.num -= 1
#             return value
#         else:
#             raise StopIteration

# for x in Countdown():
#     print(x)



# class Squares:
    
#     def __init__(self):
#         self.num = 1
        
#     def __iter__(self):
#         return self
    
#     def __next__(self):
#         if self.num <= 5:
#             value = self.num ** 2                       #Square iterator
#             self.num += 1
#             return value
#         else:
#             raise StopIteration

# for x in Squares():
    # print(x)
    
    
    
    
# ========================================================Generator==================================================
# def gen():
#     for i in range(1,6):                            #Create a generator that yields numbers from 1 to 5.
#         yield i
        
# for x in gen():
#     print(x)


# def gen():
#     for i in range(1,6):                          #Create a generator that yields square of numbers.
#         yield i *i
# for x in gen():
#     print(x)


# def gen():
#     for i in range(1,21):                        #Create a generator that yields even numbers between 1 and 20
#         if i%2==0:
#             yield i
# for x in gen():
#     print(x)


# def gen():
#     text="Hello world"
#     for i in text:                            #Create a generator that yields characters of a string.
#         yield i
# for x in gen():
#     print(x)


# def chars(text):
#     for i in text:
#         yield i                             #Create a generator that yields characters of a string.
# for x in chars("Hello"):
#     print(x)


# def gen():
#     for i in range(5,0,-1):                #Create a generator that yields numbers in reverse order.
#         yield i
# for x in gen():
#     print (x)


# def fibanocci(n):
#     a,b=0,1
#     for _ in range(n):                  #Create generator for Fibonacci sequence.
#         yield a
#         a,b=b,a+b
# for x in fibanocci(7):
#     print(x)