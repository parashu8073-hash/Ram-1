#All power is within you;you can do anything and everythig --Swami Vivekananda

#CHAPTER - 4 -----> DICTIONARY & SET

#Dictionary in python
#Dictionaries are used to store data values in key:value pairs.They are unordered, mutable(changeable) & don't allow duplicate keys
# dict = {
#   "name" : "shradha",
#   "cgpa" : 9.6,
#   "marks" : [98, 97, 95],
#   "subjects" : ("java", "c", "c++"),
#   1.2 : 1.3
# }

# print(dict)

# print(dict["name"])
# print(dict["cgpa"])
# print(dict["marks"])
# print(dict["subjects"])
# print(dict[1.2])

# dict["name"] = "Ram" #overwrite
# dict["surname"] = "K"
# print(dict)

# null_dict = {}
# null_dict["name"] = "apnacollege"
# print(null_dict)

# dict["name"], dict["cgpa"], dict["marks"]

# dict["key"] = "value" #to assign or add new

# -----------------------------------------
# Nested Dictionaries

# student = {
#   "name" : "Ram",
#   "subjects" : {
#     "phy" : 97,
#     "chem" : 98,
#     "math" : 95
#   }
# }

# print(student)
# print(student["subjects"])
# print(student["subjects"]["chem"])

# Dictionary Methods

# student = {
#   "name" : "Ram",
#   "subjects" : {
#     "phy" : 97,
#     "chem" : 98,
#     "math" : 95
#   }
# }

# print(student.keys())  #returns all keys of dictionary
# print(student["subjects"].keys())
# print(list(student.keys())) #convert into list
# print(len(student))
# print(len(list(student.keys())))

# print(student.values()) #returns all values of dictionary
# print(student["subjects"].values())
# print(list(student.values())) #convert into list

# print(student.items()) #returns all (key, val) pairs as tuples
# print(list(student.items())) #convert into list

# pairs = list(student.items())
# print(pairs[0])
# print(pairs[1])

# print(student["name"])
# print(student.get("name"))#returns the key according to value
# print(student["name2"]) #error
# print(student.get("name2")) #no error -> None 

# student.update({"city" : "yadgir", "age" : 21}) #inserts the specified items to the dictionary
# print(student)
# new_dict = {"name" : "Parashuram", "state" : "karnataka", "age" : 21}
# student.update(new_dict)
# print(student)

#Set in Python
#Set is the collection of the unordered items.
#Set is mutable but Each element in the set must be unique & immutable.

# collection = {1, 2, 3, 4, "hello", "world"}
# print(collection)
# print(type(collection))

# collection1 = {1, 2, 2, 1, "hello", "world", "world"} #repeated elements stored only once, so it resolved to {1, 2, 'hello', 'world'}
# print(collection1)
# print(type(collection1))

# collection = {} #empty dictionary
# print(type(collection))
# collection = set() #empty set
# print(type(collection))

# Set Methods

# collection = set()
# collection.add(1)  #add an element
# collection.add(2)  #add an element
# collection.add(2)  #add an element
# collection.add("Ram")  #add an element
# collection.add((1, 2, 3))  #add an element, immutable-->hashable type
# # collection.add([1, 2, 3]) #mutable-->unhashable type, 
# print(collection)

# collection.remove(1) #remove an element from set
# print(collection)
# collection.clear() #empties the set
# print(collection)
# print(len(collection))

# collection = { "hello", "apnacollege", "world", "coding", "python"}
# print(type(collection))
# print(collection.pop())

# set1 = {1, 2, 3}
# set2 = {2, 3, 4}
# print(set1.union(set2)) #combines both set values & returns new
# print(set1.intersection(set2)) #combines common values & returns new

# Let's Practice------------------------------------------

# 1.Store following word meaning in a python dictionary :
# table : "a piece of furniture", "list of facts & figures"
# cat : "a small animal"

# dictionary = {
#   "cat" : "a small animal",
#   "table" : ["a piece of furniture", "list of facts & figures"]  
# }
# print(dictionary)


# 2.you are given a list of subjects for students. Assume one classroom is required for 1 suject. How many classrooms are needed by all students.
# "python", "java", "c++", "python", "javascript", "java", "python", "java", "c++", "c"

# subjects = {
#   "python", "java", "c++", "python", "javascript", "java", "python", "java", "c++", "c"
# }
# print(len(subjects))
# print(subjects)

# 3.write a program to enter marks of 3 subjects from the user and store them in a dictionary. Start with an empty dictionary & add one by one. Use subject name as key & marks as value.

# marks ={}

# x = int(input("enter phy : "))
# marks.update({"phy" : x})

# x = int(input("enter math : "))
# marks.update({"math" : x})

# x= int(input("enter chem : "))
# marks.update({"chem" : x})

# print(marks)

# 4.Figure out a way to store 9 & 9.0 as separete values in the set.(You can take help of built-in data types)

values ={
  ("float", 9),
  ("int", 9.0)
}
print(values)
