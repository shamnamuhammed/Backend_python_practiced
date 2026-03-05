# ****************************LIST***********************************

# num=[1,2,3,5,4,56,98,78,9,7,90,0]
# num.append(679)
# print(num)
# num.append(687)
# print(num)        # create -----------
# num.extend([67,67])
# print(num)

# print(num[8])
# for i in num:   # read----------------
#     print(i)


# num[6]=7
# print(num) 

# num1=[]
# text="1223344"
# text1=list(text)
# print(text1)                #Accessing-----------------
# c=[i for i in range(5)]
# print(c)
# print(num[-1])
# print(num[2:3:])
# print(num[::-1])


# num[3]=9
# print(num)
# num.append(5)
# print(num)

# num[2:5:]=[2,3,4]
# print(num)

# num=[3,5,4,56,5,5,5,98,78,9,7,90]
# num.append(8)
# print(num)
# num.insert(3,5)
# print(num)
# if 22 not  in num:
#     num.append(22)
#     print(num)
    
    
# for i in num:
#     print (i,end=" ")
# for i in num:
#     if i%2==0:
#         print(i)
# count=0
# for i in num:
#     if i==5:
#         count+=1
# print(count)

# largest=0
# for i in num:
#     if i>largest:
#         largest=i
# print(largest)

# min=2
# for i in num:
#     if i <min:
#         min=i
# print(min)

# for i in range(len(num)):
#     if num[i]%2==0:
#         num[i]=0
# print(num)

# num=[1,2,3,45,-4,-3,-4,-5]
# for i in range(len(num)):
#     if num[i]<0:
#         num[i]=-num[i]
        
# print(num)

# sqr=0
# for i in range(len(num)):
#     sum= num[i]*2
#     print(sum)

# num[0],num[-1]=num[-1],num[0]
# print(num)

# num.pop(3)
# print(num)
# num.remove(3)
# print(num)

# temp=set(num)
# num=list(temp)
# print(num)

# for i in range(len(num)-1,-1,-1):
#     if num[i]%2==0:
#         num.pop(i)
# print(num)

# num=[x for x in num if x%2!=0]
# print(num)
# even=[]
# odd=[]
# num=[1,2,3,4,5,6]
# for x in num:
#     if x%2==0:
#         even.append(x)
#     else:
#         odd.append(x)
# print(odd)
# print(even)


# num=[1,2,3,4,5,6]
# largest=num[0]
# for x in num:
#     if x>largest:       # second largest-------------------
#         largest=x
# second=num[0]
# for x in num:
#     if x>second and x<largest:
#         second=x
        
# print(second)


# pos_count=0
# neg_count=0
# zero_count=0
# num=[1,2,3,4,-3,-4,-5,-9,0,0]
# for x in num:
#     if x>0:
#         pos_count+=1
#     elif x<0:
#         neg_count+=1
#     else:
#         zero_count+=1
# print(zero_count)
# print(pos_count)
# print(neg_count)

# num=[1,2,3,2,1]
# if num[::]==num[::-1]:
#         print("palindrome")
# else:
#         print("not an palindrome")
        
        
# num=[1,2,3,45,6,1,3,4]
# unique=[]
# for x in num:
#     if x not in unique:
#         unique.append(x)
# print(unique)
    
# num=[1,2,3,45,6,1,3,4]
# num=set(num)
# print(num)


# num=[1,2,3,4,5]
# num2=[6,7,8,9,10]
# num3=[]
# num3.extend(num)
# num3.extend(num2)
# print(num3)

# num  = [1,2,3,4,5]
# num2 = [6,7,8,9,10]
# num3=[]
# for i in range (len(num)):
#      num3.append(num[i])
#      num3.append(num2[i])

# print(num3)

# num=[1,2,3,4,6,7]
# largest=0
# for x in num:
#     if x>largest:
#         largest=x
# for x in range(largest+1):
#     if x not in num :
#          print(x)


# num=[1,1,2,3,3,3]
# checked=[]
# for x in num:
#     if x not in checked:
#         count=0
#         for y in num:
#             if x==y:
#                 count+=1
#         print(x,"->" ,count)
#         checked.append(x)


# num=[1,2,3,4,5]
# num2=[2,3,4,5,6]
# for  x in num:
#     if x in num2:
#         print(x)


# num=[0,1,0,3,12]
# count=0
# new=[]
# for x in num:
#     if x==0:
#        count+=1
#     else:
#         new.append(x)
       
# for i in range(count):
#     new.append(0)
# print(new)


# num=[[1,2,3],[4,5,6]]
# num1=[]
# for x in num:
#     num1.extend(x)
  
# print(num1)

# num=[1,2,8,6,5,9,3,5,0]
# for i in range(len(num)):
#     for j in range(len(num)-1):
#         if num[j]> num[j+1]:
#             num[j],num[j+1]=num[j+1],num[j]
# print(num)



# num=[1,2,8,6,5,9,3,5,0]
# for i in range(len(num)):
#     for j in range(len(num)-1):
#         if num[j]>num[j+1]:
#             num[j],num[j+1]=num[j+1],num[j]
# print(num)

# students=[
#     ["Rahul",21,56],
#     ["manu",18,67]
# ]
# students.append(["sinu",21,76])
# print(students)
# print(students[0])
# students[0]=["dinu",15,89]
# print(students)
# students.pop(0)
# print(students)