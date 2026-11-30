# Python is an object-oriented language, allowing us to structure
# code using classes and objects for better organization and reusability.

# Advantages of OOP:
# 1. Provides a clear structure to programs.
# 2. Makes code easier to maintain, reuse, and debug.
# 3. Helps keep your code DRY (Don't Repeat Yourself).
# 4. Allows you to build reusable applications with less code.


# ============================================================
# 1. CONSTRUCTOR (__init__)
# ============================================================

# A constructor is a special method automatically called when
# an object is created. It is used to initialize instance variables.

# Types of constructors:
# 1. Default Constructor - No parameters except self.
# 2. Parameterized Constructor - Accepts additional parameters.

# __init__(self):
# 1. __init__() is called automatically when an object is created.
# 2. It is used to initialize object attributes.
# 3. self refers to the current object.
# 4. __init__() can take additional parameters.
# 5. Every object gets its own copy of instance variables
#    initialized through self.


print("\n========== EXAMPLE 1: CONSTRUCTOR WITH PARAMETER ==========")

# This program demonstrates how a constructor initializes an object.
# It also shows how to access an object's attributes and call its method.

class MyClass:
    def __init__(self, name):
        self.name = name

    def greet(self):
        print("Hello, " + self.name + "!")

# Creating an object of the class
obj = MyClass("Jayashree")

# Accessing attributes and calling methods of the object
print("Object created! Object name:", obj.name)
print("\nCalling greet function through object\n")
obj.greet()
print()


print("\n========== EXAMPLE 2: DEFAULT CONSTRUCTOR ==========")

# This program demonstrates a constructor without additional parameters.
# The constructor initializes roll number and name when the object is created.

class Student:
    def __init__(self):
        self.rollno = 301
        self.name = "Rakhi"

s1 = Student()  # Create object

print("Rollno:", s1.rollno)
print("Name:", s1.name)
print()


# ============================================================
# 2. TYPES OF DATA MEMBERS
# ============================================================

# 1. Instance Data Member:
#    - Declared using self.
#    - Each object gets its own copy.
#    - Changes in one object do not affect other objects.

# 2. Class Data Member:
#    - Declared inside the class but outside methods.
#    - Shared by all objects of the class.
#    - Only one shared copy exists.

# 3. Private Data Member:
#    - Begins with double underscore (__).
#    - Cannot be directly accessed using its normal name outside the class.
#    - Used for data hiding and encapsulation.


print("\n========== EXAMPLE 3: TYPES OF DATA MEMBERS ==========")

# This program demonstrates class, instance and private data members.
# Two objects are created to show how instance values differ while the class value is shared.

class Student:
    college = "IMCC"  # Class Data Member

    def __init__(self, name, marks):
        self.name = name  # Instance Data Member
        self.__marks = marks  # Private Data Member

    def display(self):
        print(Student.college)
        print(self.name)
        print(self.__marks)

s1 = Student("Amit", 85)
s2 = Student("Neeta", 44)

print("Object 1 information\n")
s1.display()

print("\nObject 2 information\n")
s2.display()


print("\n========== EXAMPLE 4: INVALID MARKS ASSIGNMENT ==========")

# This program demonstrates direct modification of an instance variable.
# Unlike a private variable, the public marks variable can be assigned any value.

class Student:
    def __init__(self):
        self.marks = 0

s = Student()
s.marks = 150  # Invalid value, but Python allows this assignment
print(s.marks)


# ============================================================
# 3. GETTER AND SETTER METHODS
# ============================================================

# Getter:
# A getter method gets (reads) the value of an attribute.

# Example syntax:
# def get_variable(self):
#     return self.__variable

# Setter:
# A setter method sets (updates) the value of an attribute.

# Example syntax:
# def set_variable(self, value):
#     self.__variable = value


print("\n========== EXAMPLE 5: GETTER METHOD ==========")

# This program demonstrates how to retrieve a private variable's value.
# The getter method provides controlled access to the private marks variable.

class Student:
    def __init__(self):
        self.__marks = 85

    def get_marks(self):
        return self.__marks

s = Student()

# print(s.marks)  # Direct access is not available using this name
print(s.get_marks())


print("\n========== EXAMPLE 6: SETTER METHOD ==========")

# This program demonstrates how to modify a private variable.
# The setter method updates the marks value through a method call.

class Student:
    def __init__(self):
        self.__marks = 0

    def set_marks(self, marks):
        self.__marks = marks

s = Student()
s.set_marks(90)


print("\n========== EXAMPLE 7: GETTER + SETTER ==========")

# This program demonstrates both getter and setter methods together.
# The getter displays the original marks and the setter modifies them.

class Student:
    def __init__(self):
        self.__marks = 0

    def get_marks(self):
        return self.__marks

    def set_marks(self, marks):
        self.__marks = marks

s = Student()

print("Before Setter marks are:", s.get_marks())

s.set_marks(95)

print("After modification marks are:", s.get_marks())


# ============================================================
# 4. PROPERTY DECORATOR
# ============================================================

# The @property decorator allows us to access a getter method
# like a normal variable instead of calling it like a method.

# @marks.setter is used to update the value through the setter.
# It can also be used to apply validation before assigning a value.


print("\n========== EXAMPLE 8: USING PROPERTY DECORATOR ==========")

# This program demonstrates the @property and @marks.setter decorators.
# It allows marks to be accessed like an attribute and accepts values only between 0 and 100.

class Student:
    def __init__(self):
        self.__marks = 0

    @property
    def marks(self):
        return self.__marks

    @marks.setter
    def marks(self, value):
        if 0 <= value <= 100:
            self.__marks = value

s = Student()

s.marks = 80
print(s.marks)


# ============================================================
# 5. GETTER AND SETTER FOR MULTIPLE VARIABLES
# ============================================================

# A single setter method can accept multiple values and assign them
# to different private variables of an object.

# A getter method can retrieve and display multiple values together.


print("\n========== EXAMPLE 9: MULTIPLE VARIABLES ==========")

# This program demonstrates storing and retrieving multiple private variables.
# It accepts student details through input and validates marks before assigning them.

class Student:
    def __init__(self):
        self.__name = ""
        self.__rollno = 0
        self.__marks = 0

    # Setter Method
    def set_data(self, name, rollno, marks):
        self.__name = name
        self.__rollno = rollno

        if 0 <= marks <= 100:
            self.__marks = marks
        else:
            print("Invalid Marks")

    # Getter Method
    def get_data(self):
        print("Name:", self.__name)
        print("Roll No:", self.__rollno)
        print("Marks:", self.__marks)

# Object Creation
s1 = Student()

# Accepting multiple values
name = input("Enter Name: ")
roll = int(input("Enter Roll No: "))
marks = float(input("Enter Marks: "))

s1.set_data(name, roll, marks)

print("\nStudent Details")
s1.get_data()


# ============================================================
# 6. SEPARATE GETTER AND SETTER FOR EACH VARIABLE
# ============================================================

# Each private variable can have its own getter and setter method.
# This allows individual variables to be accessed and modified separately.


print("\n========== EXAMPLE 10: EMPLOYEE GETTER AND SETTER ==========")

# This program demonstrates separate getter and setter methods for employee details.
# It also validates salary to ensure that only positive values are accepted.

class Employee:
    def __init__(self):
        self.__empid = 0
        self.__name = ""
        self.__salary = 0

    # Setters
    def set_empid(self, empid):
        self.__empid = empid

    def set_name(self, name):
        self.__name = name

    def set_salary(self, salary):
        if salary > 0:
            self.__salary = salary
        else:
            print("Invalid Salary")

    # Getters
    def get_empid(self):
        return self.__empid

    def get_name(self):
        return self.__name

    def get_salary(self):
        return self.__salary

e1 = Employee()

e1.set_empid(1001)
e1.set_name("Rahul")
e1.set_salary(45000)

print("Employee ID:", e1.get_empid())
print("Employee Name:", e1.get_name())
print("Salary:", e1.get_salary())


# ============================================================
# 7. STUDENT RESULT SYSTEM
# ============================================================

# This program uses private variables to store student details and subject marks.
# It calculates total marks and percentage using the math module's ceil() function.


print("\n========== EXAMPLE 11: STUDENT RESULT SYSTEM ==========")

import math as m

class Student:
    def __init__(self):
        self.__name = ""
        self.__python = 0
        self.__dsa = 0
        self.__adbms = 0

    def set_marks(self, name, python, dsa, adbms):
        self.__name = name
        self.__python = python
        self.__dsa = dsa
        self.__adbms = adbms

    def get_result(self):
        total = self.__python + self.__dsa + self.__adbms
        per = m.ceil(total / 3)

        print("Name:", self.__name)
        print("Python:", self.__python)
        print("DSA:", self.__dsa)
        print("ADBMS:", self.__adbms)
        print("Total:", total)
        print("Percentage:", per)

# Direct assigning values for object 1
s1 = Student()
s1.set_marks("Sneha", 85, 90, 88)

print("Student 1\n")
s1.get_result()

# Taking input for object 2
s2 = Student()

name = input("Enter Name: ")
python = float(input("Enter Python Marks: "))
dsa = float(input("Enter DSA Marks: "))
adbms = float(input("Enter ADBMS Marks: "))

s2.set_marks(name, python, dsa, adbms)

print("Student 2 Data\n")
s2.get_result()


# ============================================================
# 8. DESTRUCTOR (__del__)
# ============================================================

# A destructor is a special method automatically called when
# an object is destroyed. It is used to release resources.

# __del__(self):
# - It is called when an object is being destroyed.
# - It can be used to release resources such as files and connections.
# - It has only the self parameter.


print("\n========== EXAMPLE 12: CONSTRUCTOR AND DESTRUCTOR ==========")

# This program demonstrates the execution of a constructor and destructor.
# The constructor is called when the object is created and del is used to delete the object.

class Student:
    def __init__(self, name):
        self.name = name
        print("Constructor called")

    def __del__(self):
        print("Destructor called")

s1 = Student("Rahul")
del s1


# ============================================================
# 9. CLASS METHOD (@classmethod)
# ============================================================

# A class method operates on class variables rather than instance variables.
# It is defined using the @classmethod decorator.

# Points to remember:
# - It belongs to the class rather than a specific object.
# - A class method receives cls as its first parameter.
# - cls refers to the class itself.


print("\n========== EXAMPLE 13: CONSTRUCTOR COUNTER USING CLASS METHOD ==========")

# This program counts the number of objects created using a class variable.
# The class method displays the total count, while the destructor decreases it when an object is deleted.

class Student:
    count = 0

    def __init__(self, name):
        self.name = name
        Student.count += 1
        print("Student Created")

    def __del__(self):
        Student.count -= 1
        print("Student Deleted")

    @classmethod
    def total_students(cls):
        print("Total Objects:", cls.count)

s1 = Student("A")
s2 = Student("B")
s3 = Student("C")

Student.total_students()

del s2

Student.total_students()


# ============================================================
# 10. FILE HANDLING USING CONSTRUCTOR AND DESTRUCTOR
# ============================================================

# A constructor can open a file when an object is created.
# A destructor can close the file when the object is destroyed.


print("\n========== EXAMPLE 14: FILE HANDLING ==========")

# This program demonstrates opening and writing to a file using a constructor.
# The destructor closes the file when the object is deleted.

class Report:
    def __init__(self, filename):
        self.file = open(filename, "w")
        print("File Opened")

    def write_data(self, text):
        self.file.write(text)

    def __del__(self):
        self.file.close()
        print("File Closed")

r1 = Report("report.txt")

r1.write_data("Python Constructor Example")

with open("report.txt", "r") as f:
    print(f.read())

del r1


# ============================================================
# 11. ANOTHER GETTER AND SETTER EXAMPLE
# ============================================================

# Getter methods return the values of private variables.
# Setter methods update the values of private variables.


print("\n========== EXAMPLE 15: EMPLOYEE GETTER AND SETTER ==========")

# This program demonstrates getter and setter methods for employee name and age.
# It modifies the employee details after creating the object.

class Employee:
    def __init__(self, name, age):
        self.__name = name
        self.__age = age

    def get_name(self):
        return self.__name

    def get_age(self):
        return self.__age

    def set_name(self, name):
        self.__name = name
        return

    def set_age(self, age):
        self.__age = age
        return

e1 = Employee("Bhavana", 24)

print("Name:", e1.get_name(), "Age:", e1.get_age())

e1.set_name("Archana")
e1.set_age(21)

print("Name:", e1.get_name(), "Age:", e1.get_age())


# ============================================================
# 12. PROPERTY OBJECT USING property()
# ============================================================

# A property object in Python is a special object that allows us to
# control access to class attributes using getter and setter methods.

# The getter and setter methods retrieve or assign values to instance
# variables while allowing access like normal attributes.

# Syntax:
# variable = property(getter_method, setter_method, "description")


print("\n========== EXAMPLE 16: USING PROPERTY FUNCTION ==========")

# This program demonstrates the property() function to create property objects.
# It allows employee name and age to be accessed and modified like normal attributes.

class Employee:
    def __init__(self, name, age):
        self.__name = name
        self.__age = age

    def get_name(self):
        return self.__name

    def get_age(self):
        return self.__age

    def set_name(self, name):
        self.__name = name
        return

    def set_age(self, age):
        self.__age = age
        return

    name = property(get_name, set_name, "name")
    age = property(get_age, set_age, "age")

e1 = Employee("Bhavana", 24)

print("Name:", e1.name, "Age:", e1.age)

e1.name = "Archana"
e1.age = 23

print("Name:", e1.name, "Age:", e1.age)
