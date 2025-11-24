#All power is within you;you can do anything and everythig --Swami Vivekananda

#CHAPTER - 5 -----> Loops

#Loops are used to repeat instructions.

#  <----WHILE LOOP---->
# count = 1
# while count <= 5 :
#   print("hello", count)
#   count +=1

# print(count)

# i = 1
# while i <= 5:
#   print(i)
#   i += 1

# i = 5
# while i >= 1:
#   print(i)
#   i -= 1

#Let's Practice

# 1.Print numbers from 1 to 100.

# num = 1
# while num <=100:
#   print(num)
#   num += 1

# 2.Print numbers from 100 to 1.

# num = 100
# while num >= 1:
#   print(num)
#   num -= 1

# 3.Print the multipliction table of a number n.

# n = int(input("Enter number: "))
# i = 1
# while i <= 10:
#   print(n*i)
#   i += 1

# 4.Print the elements of the following list using a loop: [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]

# nums = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
# print(len(nums))

# idx = 0
# while idx < len(nums):
#   print(nums[idx])
#   idx += 1

# 5.Search for a number x this tuple using loop:(1, 4, 9, 16, 25, 36, 49, 64, 81, 100)

# nums = (1, 4, 9, 16, 25, 36, 49, 64, 81, 100)

# x= int(input("Enter number: "))

# i = 0
# while i < len(nums):
#   if(nums[i] == x):
#      print("FOUND at idx","[",i,"]")
#   i += 1 

#Break & Continue-------->

#Break : used to terminate the loop when encountered.

#Continue : terminates execution in the current iteration & continues execution of the loop with the next iteration.

# i = 1
# while i <= 5:
#   print(i)
#   if(i == 3):
#     break
#   i += 1
# print("end of loop")


# nums = (1, 4, 9, 16, 25, 36, 49, 64, 81, 100)

# x= int(input("Enter number: "))

# i = 0
# while i < len(nums):
#   if(nums[i] == x):
#      print("FOUND at idx","[",i,"]")
#      break
#   else:
#      print("Finding.......")
#   i += 1 
# print("end of loop")


# i = 1
# while i <= 10:
#   if(i % 2 != 0):
#     i += 1
#     continue #skip
#   print(i)
#   i += 1

# for loop --------------->
#loops are used for sequential. for traversing list, string, tuples etc.

# nums = [1, 2, 3, 4, 5]

# for val in nums:
#   print(val)

# veggies = ["potato", "brinjal", "ladyfinger", "cucumber"]

# for val in veggies:
#   print(val)

# tup = (1, 2, 3, 4, 2, 8 , 9)

# for num in tup:
#   print(num)

# str = "Parashuram"

# for char in str:
#   if(char == 's'):
#     print("o found")
#     break
#   print(char)
# else:
#   print("End")

#let's practice

#using for

# 1.Print the elements of the following list using a loop:[1, 4, 9, 16, 25, 36, 49, 64, 81, 100]

# nums  = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]

# for el in nums:
#   print(el)

# Search for a number x in the tuple using loop:(1, 4, 9, 16, 25, 36, 49, 64, 81, 100)

# nums  = (1, 4, 9, 16, 25, 36, 49, 64, 81, 100, 49)
# x = 49

# idx = 0
# for el in nums:
#   if(el == x):
#     print("number found at idx", idx)
#     break
#   idx += 1

#range()
#Range functions returns a sequence of numbers, starting from 0 by default, and increments by 1(by default), and stops before a specified number.

#range (start?, stop, step?)

# print(range(5))

# seq = range(5)

# for i in seq:
#   print(i)
       #or
# for i in range(10):
#   print(i)

# for i in range(2,10):
#   print(i)
  
# for i in range(2,10,2):
#     print(i)

# for i in range(2,101,2):#even numbers
#     print(i)
  
# for i in range(1,100,2):#odd number
#     print(i)

# Let's Practice
# using for & range()

# 1.Print numbers from 1 to 100.

# for i in range(1,101):
#        print(i)

 # 2.Print numbers from 100 to 1.

# for i in range(100,0,-1):
#        print(i)

# 3.Print the multiplication table of a number n.

n= int(input("Enter number : "))

for i in range(1,11):
       print(n*i)
       
       
       
  
