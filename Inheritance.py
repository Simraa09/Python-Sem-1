# INHERITANCE
# ============================================================

# Inheritance is a mechanism in which one class acquires the properties
# and methods of another class.

# Advantages of Inheritance:
# 1. Code Reusability
# 2. Reduced Redundancy
# 3. Easy Maintenance


# ============================================================
# 1. SINGLE INHERITANCE
# ============================================================

# Single inheritance is the simplest form of inheritance where a child
# class inherits attributes and methods from only one parent class.

# Syntax:
# class A:
#     pass
#
# class B(A):
#     pass


print("\n========== EXAMPLE 1: SINGLE INHERITANCE ==========")

# This program demonstrates single inheritance using Parent and Child classes.
# The child object can access both its own method and the parent class method.

# Parent class
class Parent:
    def parentMethod(self):
        print("Calling parent method")

# Child class
class Child(Parent):
    def childMethod(self):
        print("Calling child method")

# Instance of child
c = Child()

# Calling methods
c.childMethod()
c.parentMethod()


# ============================================================
# 2. MULTIPLE INHERITANCE
# ============================================================

# Multiple inheritance in Python allows a class to inherit from
# more than one parent class.

# Points to remember:
# 1. The child class inherits attributes and methods from all parents.
# 2. The child can override methods inherited from any parent.
# 3. It allows combining functionality from multiple classes.


print("\n========== EXAMPLE 2: MULTIPLE INHERITANCE ==========")

# This program demonstrates multiple inheritance using Father and Mother classes.
# The Child class inherits and accesses methods from both parent classes.

class Father:
    def skill1(self):
        print("Father's skill: Gardening")

class Mother:
    def skill2(self):
        print("Mother's skill: Cooking")

class Child(Father, Mother):
    pass

c = Child()

c.skill1()
c.skill2()


# ============================================================
# 3. METHOD RESOLUTION ORDER (MRO)
# ============================================================

# When methods with the same name are defined in multiple parent classes,
# Python follows a specific order to decide which method to execute.

# This order is called Method Resolution Order (MRO).

# MRO Algorithm:
# 1. First, Python looks for the method in the child class itself.
# 2. If not found, it searches the parent classes in the order listed.
# 3. This continues until the method is found or all classes are searched.

# MRO is determined using the C3 Linearization algorithm.

# Syntax:
# ClassName.mro()


print("\n========== EXAMPLE 3: METHOD RESOLUTION ORDER ==========")

# This program demonstrates MRO when both parent classes have the same method.
# Since Father is listed first, Python executes Father's skill() method first.

class Father:
    def skill(self):
        print("Father's skill: Gardening")

class Mother:
    def skill(self):
        print("Mother's skill: Cooking")

class Child(Father, Mother):
    pass

c = Child()
c.skill()

print("\nMethod Resolution Order:")
print(Child.mro())


# Another example of multiple inheritance with different methods

print("\n========== EXAMPLE 4: MULTIPLE INHERITANCE WITH DIFFERENT METHODS ==========")

# This program demonstrates a student inheriting academic and sports functionality.
# The Student class can access methods from both Academic and Sports classes.

class Academic:
    def study(self):
        print("Studying MCA Subjects")

class Sports:
    def play(self):
        print("Playing Cricket")

class Student(Academic, Sports):
    pass

s = Student()

s.study()
s.play()


# ============================================================
# 4. USING super() IN MULTIPLE INHERITANCE
# ============================================================

# The super() function is used by a child class to call a method
# from the next class in the inheritance hierarchy.

# In multiple inheritance, super() strictly follows the MRO order
# to determine which method to call.


print("\n========== EXAMPLE 5: USING super() IN MULTIPLE INHERITANCE ==========")

# This program demonstrates how super() works in multiple inheritance.
# Each class calls the next class's show() method according to the MRO.

class A:
    def show(self):
        print("Class A")

class B(A):
    def show(self):
        print("Class B")
        super().show()

class C(A):
    def show(self):
        print("Class C")
        super().show()

class D(B, C):
    def show(self):
        print("Class D")
        super().show()

d = D()
d.show()

print("\nMethod Resolution Order:")
print(D.mro())


# ============================================================
# 5. RESULT MANAGEMENT USING MULTIPLE INHERITANCE
# ============================================================

# Multiple inheritance can be used to combine different functionalities
# from separate classes into one child class.


print("\n========== EXAMPLE 6: RESULT MANAGEMENT ==========")

# This program demonstrates result calculation using multiple inheritance.
# The Result class inherits internal and external marks from two parent classes.

class InternalMarks:
    def internal(self):
        return 25

class ExternalMarks:
    def external(self):
        return 65

class Result(InternalMarks, ExternalMarks):
    def total(self):
        print("Total =", self.internal() + self.external())

r = Result()
r.total()


# ============================================================
# 6. MULTILEVEL INHERITANCE
# ============================================================

# Multilevel inheritance happens hierarchically such that a derived
# class inherits from another derived class.

# Structure:
# Base Class (Parent)
#       |
# Derived Class (Child)
#       |
# Sub-derived Class (Sub-child)

# The class at the top is called the base class or parent class.
# The middle class is called the derived class or child class.
# The bottom class is called the sub-derived class or sub-child class.


print("\n========== EXAMPLE 7: MULTILEVEL INHERITANCE - STUDENT DETAILS ==========")

# This program demonstrates multilevel inheritance using three classes.
# PlacementStudent inherits methods from MCAStudent as well as Student.

class Student:
    def get_student(self):
        self.name = input("Enter Name: ")

class MCAStudent(Student):
    def get_course(self):
        self.course = "MCA"

class PlacementStudent(MCAStudent):
    def get_company(self):
        self.company = input("Enter Company Name: ")

    def display(self):
        print("Name:", self.name)
        print("Course:", self.course)
        print("Company:", self.company)

p = PlacementStudent()

p.get_student()
p.get_course()
p.get_company()
p.display()


print("\n========== EXAMPLE 8: MULTILEVEL INHERITANCE - RESULT ==========")

# This program demonstrates multilevel inheritance for calculating student results.
# Result inherits student details from Student and marks functionality from Marks.

class Student:
    def accept(self):
        self.name = input("Enter Name: ")

class Marks(Student):
    def get_marks(self):
        self.marks = float(input("Enter Marks: "))

class Result(Marks):
    def calculate(self):
        if self.marks >= 40:
            self.status = "Pass"
        else:
            self.status = "Fail"

    def display(self):
        print("Name:", self.name)
        print("Marks:", self.marks)
        print("Result:", self.status)

r = Result()

r.accept()
r.get_marks()
r.calculate()
r.display()
