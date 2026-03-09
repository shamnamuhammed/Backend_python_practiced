# num=[1,2,3,4,5,6]
# result=list(map(lambda x: x*x,num))          #Use map() with lambda to square each number in a list.
# print(result)

# num=[1,2,3,4,5]
# result=list(map(lambda x: str(x),num))         #Use map() to convert a list of integers into strings.
# print(result)


# num=[1,2,3,4]
# result=list(map(lambda x: x+5,num))             #Use map() with lambda to find cube of each number.
# print(result)

# num=[9,4,8,6,2]
# result=list(map(lambda x: x**3,num))           #Convert a list of strings to uppercase using map()
# print(result)


# text=["Python","java","c"]                         #Convert a list of strings to uppercase using map().
# result=list(map(lambda text: text.upper(),text))         
# print(result)


# word=["Python","java","c"] 
# result=list(map(lambda x: len(x),word))             #Convert a list of words to their lengths using map().
# print(result)


# num=[1,2,3,4]
# num1=[5,6,7,8]
# result=list(map(lambda n,m:n*m,num,num1))             #Use map() to multiply two lists element-wise.
# print(result)


# words=[" python "," java "," c++ "," go "]
# result=list(map(lambda x:x.strip(),words))            #Use map() to remove spaces from each string in list.
# print(result)


# ====================================================Filter=========================================

# num=[1,2,3,4,5,6,7,8,9]
# result=list(filter(lambda x:x%2==0,num))            #Use filter() with lambda to get even numbers from a list.
# print(result)


# num=[1,2,3,4,5,6,7,8,9]
# odd=list(filter(lambda x: x%2!=0,num))               #Use filter() to get odd numbers.
# print(odd)


# num=[10,60,30,80,25]
# greater=list(filter(lambda x:x>50,num))               #Filter numbers greater than 50. 
# print(greater)


# num=[1,2,3,4,5,6,7,8,9,10,11,12]
# divisible=list(filter(lambda x: x%3==0,num))            #Filter numbers divisible by 3.
# print(divisible)

# text=["cat","tiger","lion","dog","elephant"]
# long=list(filter(lambda x: len(x)>4,text))               #Filter words longer than 4 characters
# print(long)


# num=[4,3,-3,4,-6,9,-5]
# check=list(filter(lambda x: x>0,num))                      #Filter positive numbers from a list.
# print(check)

# text="python"
# vowel="aeiouAEIOU"
# check=list(filter(lambda x:x in vowel ,text))             #Filter vowels from a string using filter.
# print(check)


# num=[12,45,22,88,66,77,90,87,25,34,54,43,47,36]
# check=list(filter(lambda x:20<x<50,num))                  #Filter numbers between 20 and 50.
# print(check)


# =================================================Reduce===========================================


# from functools import reduce
# numbers=[1,2,3,4,5,6]                                 #Use reduce() to find sum of list elements.
# result=reduce(lambda x,y:x+y,numbers)
# print(result)


# from functools import reduce
# num=[1,2,3,4]                                         #Use reduce() to find product of list elements.
# result=reduce(lambda x,y:x*y,num)
# print(result)


# from functools import reduce
# num=[19,92,73,44]
# result=reduce(lambda x,y:x if x>y else y ,num)           #Use reduce() to find maximum number in list.
# print(result)


# from functools import reduce
# num=[1,2,11,3,42]
# result=reduce(lambda x,y: x if x<y else y, num)          #Use reduce() to find minimum number in list.
# print(result)



# from functools import reduce
# words=["Hello", "Python", "World"]                       #Use reduce() to concatenate strings in a list.
# result=reduce(lambda x,y:x+" " +y,words)
# print(result)



# =========================combine filter,map,reduce========================


# num=[1,2,3,4,5,6,7,8]
# even=list(filter(lambda x: x%2==0,num))                  #First filter even numbers, then square them using map().
# result=list(map(lambda x: x*x,even))
# print(result)


# num=[11,2,2,1,3,4,44]
# greater=list(filter(lambda x: x>10,num))                 #Filter numbers greater than 10, then double them.
# result=list(map(lambda x: x*2,greater))
# print(result)


# text=["python","java","golang","c++"]
# longer=list(filter(lambda x: len(x)>3,text))
# result=list(map(lambda x: x.upper(),longer))                #Filter words longer than 3 letters, then convert them to uppercase.
# print(result)



# from functools import reduce
# num=[1,2,3,4,5]
# square=list(map(lambda x: x*x,num))                     #Find sum of squares of numbers using map + reduce.
# result=reduce(lambda x,y: x+y,square)
# print(square)
# print(result)