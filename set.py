# data=[1,1,2,3,4,4,5,6,6,7]                      #Count unique numbers in a list
# new=set(data)
# # print(new)

# data=[1,1,2,3,4,4,5,6,6,7]
# new=[]
# for x in data:                       #Remove duplicates but keep original order
#     if x not in new:
#         new.append(x)
    
        
# print(new)


# num={1,3,5,6,8,9}
# for x in num:                              #Check if element exists in set
#     if x==6:
#         print("exist")


# num={1,2,3,4,5}
# num.update([4,5,6])
# print(num)



# num={1,2,3}
# new={4,5,6}                #add multiple element
# for x in new:
#     num.add(x) 
# print(num)

# num={1,2,3}
# num1={5,6,7}
# num2=num|num1
# print(num2)


# num={1,2,3,4,9}
# count=0
# for i in num:            #Find length of set without using len()
#     count+=1
# print(count)

# num={1,2,3,4,5}
# num1={6,7,8,9,10}

# num.update(num1)
# print(num)


# num={1,2,3,4,5}
# num1={6,5,7,8,9,10}
# num2=set()
# for x in num:                          #Find intersection manually (without &)
#     if x in num1:
#         num2.add(x)
# print(num2)


# num={1,2,3,4,5}
# num1={6,5,7,8,9,10}
# num3=set()
# for x in num:
#      if x not in num1:
#          num3.add(x)                    #Find symmetric difference manually
# for x in num1:
#     if x not in num:
#         num3.add(x)
# print(num3)


# num={1,2,3,4,5}
# num1={1,2,3,4,5,6,7,8}
# is_subset=True
# for x in num :
#     if x not in num1:
#      is_subset=False
#      break
# if is_subset:
#     print("subset")
# else:
#     print("not subset")