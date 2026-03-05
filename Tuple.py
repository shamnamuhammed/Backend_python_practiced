# num=()
# num1=(1,)
# num2=(1,2,3,4,5,6,)
# num3=[1,2,3]
# num4=tuple(num3)
# print(type(num4))
# text="Python"
# tup=tuple(text)
# print(type(tup))
# print(tup)

# num=(1,2,3,45,5)
# print(num[0])
# print(num[-1])
# print(num[2:3:])
# print(num[:4:])
# print(num[::-1])
# print(num[::2])
# print(num[2::])


# data = (10, 20,20, 30, 40, 50)
# num=data.index(30)
# print(num)

# if 100 in data:
#         print("true")
# else:
#         print("false")
# count=0
# for x in data:
#     if x==20:
#         count+=1
# print(count)
# new=[]
# for x in data:
#     if x>25:
#         new.append(x)
# print(new)
# new=[]
# for i  in range(len(data)):
#     if i%2==0:
#         new.append(data[i])
# print(new)


# data = (10, 20,20, 30, 40, 50)

# temp=list(data)
# temp.insert(3,89)
# temp.append(40)
# temp.extend([70,32])
# data=tuple(temp)
# print(data)
# largest=0
# for x in data:
#     if x>largest:
#         largest=x
# print(largest)

# min=data[0]
# for x in data:
#     if x<min:
#         min=x
# print(min)


# largest=data[0]

# for x in data:
#     if x>largest:
#         largest=x
# second=data[0]

# for x in data:
#     if x>second and x<largest:
#         second=x
# print(second)
# data = (10, 20,20,15,17, 30, 40, 50)
# odd_count=0
# even_count=0
# for x in data:
#     if x%2==0:
#         even_count+=1
#     else:
#         odd_count+=1
# print(odd_count)
# print(even_count)

# data = (10,17,15,11, 20, 30, 40, 50)
# total=0
# for x in data:
#     total+=x
# print(total)
# temp=list(data)
# temp[-1]=60
# data=tuple(temp)
# print(data)
# new=()
# for x in data:
#     if x%2==0:
#         new=new+(0,)
#     else:   
#        new=new=(x,)
# print(new)
# new=()
# for x  in data:
#     new=new +  (x*2,)
# print(new)

# new=()
# temp=list(data)
# temp[0],temp[-1]=temp[-1],temp[0]
# data=tuple(temp)
# print(data)

# data = (10,17,15,11, 20, 30, 40, 50)
# temp=list(data)
# temp.pop(2)

# data=(tuple(temp))
# print(data)

# data = (10,17,15,11, 20,20,40, 30, 40, 50)
# unique=()
# for x in data:
#     if x not in unique:
#         unique=unique+(x,)
# print(unique)
# data = (10,-17,-15,-11, -20,20,40, 30, 40, 50)
# new=()
# for x in data:
#     if x>0:
#         new=new+(x,)
# print(new)

# person=("Shamna",21,"calicut")
# name,age,city=person
# # print(name)
# name,city=city,name
# person=name,age,city
# print(person)

# person=("Shamna",21,"calicut")
# name,_,city=person

# # person=(person[-1],)+person[1:-1]+(person[0],)
# print(person)

# num=(1,3,5,78,9,-3,-7,3)
# temp=list(num)
# temp[0],temp[-1]=temp[-1],temp[0]
# num=tuple(temp)
# print(num)
# new=[]
# temp=list(num)
# for x in temp:
#     if x >0:
#         new.append(x)
# print(tuple(new))
    
# new=()
# for x  in num:
#     if x>0:
#         new=new+(x,)
# print(new)

# person=("shamna",23,"mumbai")
# name,age,city=person
# name,city=city,name
# person=name,age,city
# print(person)

# name,_,city=person
# print(name)
# print(age)
# print(city)
# first,*rest=person
# print(rest)


# num=(1,2,3,4,5,4,3,2,1)
# if num[::]==num[::-1]:
#     print("palindrome")
# else:
#     print("Not an palindrome")



# num=(1,2,3,2,2,3,3,4,5,1,6)
# new=()

# for x in num:
#     if x not in new:
#         count=0
#         for y in num:
#             if x==y:
#              count+=1
#         print(x,"->" ,count)
#         new=new+(x,)
    
# data=(1,2,3,4,5)
# data1=(5,6,7,8,9)
# data3=()
# for x in data:                #Merge Two Tuples Without Using +
#     data3=data3+(x,)
# for x in data1:
#      data3=data3+(x,)
# print(data3)


# data=(1,2,3,4,5,)
# new=()
# new=new+(data[-1],)
# for i in range(len(data)-1):
#     new=new+(data[i],)
# print(new)

# data1=(1,2,3,4)
# data2=(3,2,5,6,7)
# new=()
# for x in data1:
#     if x in data2:
#         new=new+(x,)
# print(new)

# data = (1, (2,3), (4,(5,6)))
# print(data[1][1])
# print(data[2][1][0])
# temp=list(data)                 #Replace 6 with 100 (indirect)
# inner=list(temp[2][1])
# inner[1]=100
# temp[2]=(temp[2][0],tuple(inner))
# data=tuple(temp)
# print(data)


# data=((1,2),(3,4))
# new=()
# for x in data:
#     for y in x:
#         new=new+(y,)
# print(new)


# data=(("a",1),("b",2))           Convert Tuple to Dictionary(  #
# new={}
# for x in data:
#     key=data[0]
#     value=data[1]
#     new[key]=value
# print(new)    