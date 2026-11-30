# OPERATOR OVERLOADING
# ============================================================

# Operator overloading is a feature in Python that enables the same
# operator to perform different actions depending on the type of objects.

# Python uses magic methods (also called dunder methods)
# to overload operators.

# Commonly Used Magic Methods:

# Operator       Magic Method
# +              __add__()
# -              __sub__()
# *              __mul__()
# /              __truediv__()
# ==             __eq__()
# >              __gt__()
# <              __lt__()
# str()          __str__()

# Commonly Overloaded Operators:

# 1. Arithmetic Operators:
#    + (__add__), - (__sub__), * (__mul__), / (__truediv__)

# 2. Comparison Operators:
#    == (__eq__), < (__lt__), > (__gt__)

# 3. Unary Operators:
#    - (__neg__), + (__pos__)

# 4. Container Methods:
#    len() (__len__), indexing [] (__getitem__),
#    assignment []= (__setitem__)

# Logical operators (and, or) and identity operator (is)
# cannot be overloaded.

# Advantages of Operator Overloading:
# 1. Improved readability.
# 2. Consistency with built-in types.
# 3. Less boilerplate code.
# 4. Custom behavior for user-defined classes.
# 5. Enhanced functionality.


print("\n========== EXAMPLE 1: OPERATOR OVERLOADING USING + ==========")

# This program demonstrates overloading the + operator using __add__().
# It adds the marks values of two Student objects.

class Student:
    def __init__(self, marks):
        self.marks = marks

    def __add__(self, other):
        return self.marks + other.marks

# s1 = Student(int(input("Enter value ")))
s2 = Student("50")
s1 = Student("Good ")

print("Total:", s1 + s2)


print("\n========== EXAMPLE 2: OVERLOADING COMPARISON OPERATOR > ==========")

# This program demonstrates overloading the > operator using __gt__().
# It compares the values of two objects and displays which object is greater.

class A:
    def __init__(self, a):
        self.a = a

    def __gt__(self, other):
        return self.a > other.a

ob1 = A(int(input("Enter first object 1 value: ")))
ob2 = A(int(input("Enter first object 2 value: ")))

if ob1 > ob2:
    print("ob1 is greater than ob2")
else:
    print("ob2 is greater than ob1")


print("\n========== EXAMPLE 3: OVERLOADING < AND == OPERATORS ==========")

# This program demonstrates overloading the less than and equal to operators.
# __lt__() compares two objects, while __eq__() checks whether their values are equal.

class A:
    def __init__(self, a):
        self.a = a

    def __lt__(self, other):
        return self.a < other.a

    def __eq__(self, other):
        return self.a == other.a

# ob1 = A(2)
# ob2 = A(3)

ob1 = A(int(input("Enter first object 1 value: ")))
ob2 = A(int(input("Enter first object 2 value: ")))

if ob1 < ob2:
    print("ob1 is less than ob2")
else:
    print("ob2 is less than or equal to ob1")

print("\nEnter values for comparison")

ob3 = A(int(input("Enter first object 3 value: ")))
ob4 = A(int(input("Enter first object 4 value: ")))

if ob3 == ob4:
    print("Both are equal")
else:
    print("Not equal")


# ============================================================
# 2. STATIC METHOD
# ============================================================

# A static method is a method inside a class that does not use
# self or cls.

# It behaves like a regular function but is placed inside a class
# because it logically belongs to that class.

# It is defined using the @staticmethod decorator.

# Features:
# 1. Does not receive self or cls automatically.
# 2. Does not depend on instance or class variables.
# 3. Used for utility operations.
# 4. Helps organize related functions inside a class.

# Syntax:

# class MyClass:
#     @staticmethod
#     def my_method(arg1, arg2):
#         return arg1 + arg2

# Why Static Methods Are Useful:
# 1. They eliminate the need for self.
# 2. They avoid automatic instance method binding.
# 3. They improve readability.
# 4. They allow overriding in subclasses.


print("\n========== EXAMPLE 4: STATIC METHOD - CALCULATOR ==========")

# This program demonstrates a static method using the @staticmethod decorator.
# It calculates the area of a rectangle without creating an object.

class Calculator:
    @staticmethod
    def area_rectangle(length, width):
        return length * width

print(Calculator.area_rectangle(10, 5))


print("\n========== EXAMPLE 5: STATIC METHOD - TEMPERATURE CONVERSION ==========")

# This program demonstrates temperature conversion using a static method.
# It converts Celsius into Fahrenheit without using instance or class variables.

class Temperature:
    @staticmethod
    def celsius_to_fahrenheit(c):
        return (c * 9/5) + 32

print(Temperature.celsius_to_fahrenheit(30))


# ============================================================
# 3. DELEGATION
# ============================================================

# Delegation is when one object passes (delegates) a task to another
# object instead of performing the task itself.

# It is often used to reuse functionality without inheritance.

# Delegation represents a HAS-A relationship.

# Advantages of Delegation:
# 1. Code Reusability
# 2. Better Modularity
# 3. Easier Maintenance
# 4. Reduces Code Duplication


print("\n========== EXAMPLE 6: DELEGATION - CAR AND ENGINE ==========")

# This program demonstrates delegation using Car and Engine classes.
# The Car object delegates the engine starting task to an Engine object.

class Engine:
    def start(self):
        print("Engine Started")

class Car:
    def __init__(self):
        self.engine = Engine()

    def drive(self):
        self.engine.start()
        print("Car Moving")

c = Car()
c.drive()


print("\n========== EXAMPLE 7: DELEGATION - BANK AND ACCOUNT ==========")

# This program demonstrates delegation between Bank and Account classes.
# The Bank object delegates the account display task to an Account object.

class Account:
    def display(self):
        print("Account Details")

class Bank:
    def __init__(self):
        self.acc = Account()

    def show(self):
        self.acc.display()

b = Bank()
b.show()


print("\n========== EXAMPLE 8: MULTIPLE DELEGATION ==========")

# This program demonstrates multiple delegation using Printer and Scanner classes.
# The Photocopier object delegates printing and scanning tasks to separate objects.

class Printer:
    def print_doc(self):
        print("Printing Document")

class Scanner:
    def scan_doc(self):
        print("Scanning Document")

class Photocopier:
    def __init__(self):
        self.printer = Printer()
        self.scanner = Scanner()

    def do_work(self):
        self.printer.print_doc()
        self.scanner.scan_doc()

p = Photocopier()
p.do_work()


# ============================================================
# 4. CONTAINER CLASS
# ============================================================

# A container class is a class that holds (contains) other objects,
# often in a list, dictionary or another collection.

# Features:
# 1. A container class contains objects of another class as its members.
# 2. It manages and stores multiple objects.
# 3. It can provide custom access and behavior for contained objects.

# A container class represents a HAS-A relationship.


print("\n========== EXAMPLE 9: CONTAINER CLASS - DEPARTMENT AND STUDENT ==========")

# This program demonstrates a Department class containing Student objects.
# The Department stores multiple students in a list and displays their names.

class Student:
    def __init__(self, name):
        self.name = name

class Department:
    def __init__(self):
        self.students = []

    def add_student(self, s):
        self.students.append(s)

    def show(self):
        for s in self.students:
            print(s.name)

d = Department()

d.add_student(Student("Amit"))
d.add_student(Student("Riya"))

d.show()


print("\n========== EXAMPLE 10: CONTAINER CLASS - TEAM AND PLAYERS ==========")

# This program demonstrates a Team class containing multiple Player objects.
# Each player is added to a list and the team displays all player names.

class Player:
    def __init__(self, name):
        self.name = name

class Team:
    def __init__(self):
        self.players = []

    def add_player(self, player):
        self.players.append(player)

    def display_team(self):
        for p in self.players:
            print(p.name)

team = Team()

team.add_player(Player("Virat"))
team.add_player(Player("Rohit"))
team.add_player(Player("Hardik"))

team.display_team()


print("\n========== EXAMPLE 11: CONTAINER CLASS - BUS AND PASSENGERS ==========")

# This program demonstrates a Bus class containing Passenger objects.
# It displays passenger names and calculates the total number of passengers using len().

class Passenger:
    def __init__(self, name):
        self.name = name

class Bus:
    def __init__(self):
        self.passengers = []

    def add_passenger(self, p):
        self.passengers.append(p)

    def show(self):
        for p in self.passengers:
            print(p.name)

bus = Bus()

bus.add_passenger(Passenger("Ram"))
bus.add_passenger(Passenger("Shyam"))

bus.show()

print("Number of passengers are:", len(bus.passengers))


# ============================================================
# 5. SUMMARY
# ============================================================

# Operator Overloading:
# Giving additional meaning to operators using magic methods.

# Static Method:
# A method that does not use instance or class variables.

# Class Method:
# A method that works with class variables using cls.

# Delegation:
# One object forwards work to another object.
# It represents a HAS-A relationship.

# Container Class:
# A class that stores and manages objects of another class.

# HAS-A Relationship:
# A relationship formed through delegation and container classes.
