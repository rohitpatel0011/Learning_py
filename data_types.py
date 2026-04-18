"""1. Integer
   data type => 1,23,45,4,563,435,254,234,2,634,654324534523464,56545,,6,65,6456,2354,235,4363456,3,543244,643,532,54,35234,2354342,522342355334334,4,34,3434,44,3,3,4,4,5,34
2. Float
   Data type => 1.33333, 5.7, 234.1, 0.05,
3 String
   data type => " if82348237498", '78349823',"78349823

4.boolean
  Data type  => True, false

5.List
 ["ashu", 3423, True, False] liner form (ordered form)

6. Tuple
 (2,,43,5,34,23,4)
 """
# person_info =  ["ashu", 3423, True, False]
# person_name= person_info[1]
# print(person_name)
# person_info[0] = "rohit"
# print(person_info)
#! Tuple
student1 = ("ashu", 234, False,"34r423")
# print(student1)
#! Set
student_roll= {1,1,2,3,4,4,5,6, "s", "s"}
# print(student_roll)
#! Dictonary
person ={"name":"ashutosh",
         "age": 23,
         "sex": "male",
         "isAdmin" : True
         }
person1_name = person["name"]
person1_age = person["age"]

print(person1_name, person1_age)
# "name":"ashutosh" key

print(type(student1)) 
print(type(person))
print(type(student_roll))