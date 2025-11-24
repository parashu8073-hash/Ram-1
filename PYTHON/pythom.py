# a = int(input("Enter first number: "))
# b = int(input("Enter second number: "))
# c = int(input("Enter third number: "))
# d = int(input("Enter fourth number: "))

# if(a >= b and a >= c and a >= d):
#   print("first number is largest", a)
# elif(b >= c and b >= d):
#   print("second number is largest", b)
# elif(c >= d):
#   print("third number is largest", c)
# else:
#   print("fourth number is largest", d)


#list methods--->
# list = ["banana", "litchi", "apple"]
# list.append("mango")
# print(list)
# list.sort()
# print(list)
# list.sort(reverse=True)
# print(list)
# list.reverse()
# print(list)
# list.insert(1,"graps")
# print(list)
# list.remove("graps")
# print(list)
# list.pop(1)
# print(list)

#tuples --->
# tup = (2, 1, 3, 1)
# print(tup[0])
# print(tup[1])


# tup = (1,)
# print(tup)
# print(type(tup))


# tup = (1)
# print(tup)
# print(type(tup))


#tuple slicing--->
# tup = (1, 2, 3, 4)
# print(tup[1:3])


#tuple methods --->
# tup = (1, 2, 3, 4, 2)
# print(tup.index(2)) #returns index of first occurrence 
# print(tup.count(2)) #counts total occurrences

#let's practice --->
# 1.write a program to ask to enter names of their 3 favorite movies & store them in a list.
# movies = []
# mov1 = input("enter 1st movie: ")
# mov2 = input("enter 2nd movie: ")
# mov3 = input("enter 3rd movie: ")

# movies.append(mov1)
# movies.append(mov2)
# movies.append(mov3)
# print(movies)

             #OR

# movies = []
# movies.append(input("enter 1st movie: "))
# movies.append(input("enter 2nd movie: "))
# movies.append(input("enter 3rd movie: "))
# print(movies)


# 2.write a program to check if a list contains a palindrome of elements. (Hint: use copy() method)
# list1 = [1, 2, 3, 2, 1]
# copy_list1 = list1.copy()
# copy_list1.reverse()
# if(copy_list1 == list1):
#   print("palindrome")
# else:
#   print("NOT palindrome")

# list1 = []
# list1.append(input("enter 1st nubmber: "))
# list1.append(input("enter 2nd nubmber: "))
# list1.append(input("enter 3rd nubmber: "))
# list1.append(input("enter 4th nubmber: "))
# list1.append(input("enter 5th nubmber: "))
# print(list1)

# copy_list1 = list1.copy()
# copy_list1.reverse()
# if(copy_list1 == list1):
#   print("palindrome")
# else:
#   print("NOT palindrome")


# 3.write a program to count the number of students with the "A" grade in the following tuple.  ["C", "D", "A", "A", "B", "B", "A"]
# grade = ["C", "D", "A", "A", "B", "B", "A"]
# print(grade.count("A"))

# 4.Store the above values in a list & sort them from "A" to "D".
grade = ["C", "D", "A", "A", "B", "B", "A"]
grade.sort()
print(grade)