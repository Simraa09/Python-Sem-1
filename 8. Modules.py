# 1. User-Defined Modules
# Create a module by saving code in a .py file.
# Use import to access its functions.
# Syntax: module_name.function_name()


import mymodule as m
m.greet_person('jay')
m.change_case('We are Testing Change CASE ')
print()


# Import a Specific Function
from mymodule import greet_person
greet_person('jayashree')
print()


# 2. Built-in Functions: min() and max()
x = min(5, 10, 25)
y = max(5, 10, 25)
print(x)
print(y)
print()


# 3. Math Module
import math
x = math.ceil(1.4)
y = math.floor(1.4)
print(x)
print(y)
print("Factorial is " ,math.factorial(5))
print("Square root is ", math.sqrt(625))
print()


# 4. Random Module
# randint(a, b)  -> Random integer
# random()       -> Random float between 0 and 1
# choice(seq)    -> Random element
# shuffle(list)  -> Shuffle a list

import random
x=random.randint(1,10)
subject = ("Python","ADBMS", "DSA")
mychoice=random.choice(subject)
print(mychoice)
print(x)
print()


# 5. DateTime Module
# date.today()   -> Current date
# datetime.now() -> Current date and time
# timedelta()    -> Date arithmetic

import datetime as d
print(d.date.today())
print(d.datetime.now())
print(d.timedelta())
print()


# Date Arithmetic Using timedelta
from datetime import datetime, timedelta
now = datetime.now()
future_date = now + timedelta(days=10) # 10 days in the future
past_date = now - timedelta(hours=5) # 5 hours in the past
print("After 10 Days ",future_date)
print("5 hrs before", past_date)
date1 = datetime(2026, 11, 1)
date2 = datetime(2026, 12, 16)
interval = date2 - date1
print(interval) 
print()


# 6. Lambda Functions
# map () -> Transform each element
#        -> Iterable of modified values
# filter () -> Select elements meeting a condition
#           -> Iterable of filtered values
# Reduce () -> Combine elements into one value
#           -> Single value

# Functional programming map()
# Map: Double Each Number
nums = [1, 2, 3, 4]
result = list(map(lambda x: x * 2, nums))
print(result)
print()

# Map: Convert Names to Uppercase
names = ["amit", "raj", "neha"]
result = list(map(str.upper, names))
print(result)
print()


# Functional programming filter()
# Filter: Print Even Numbers
nums = [1, 2, 3, 4, 5, 6]
result = list(filter(lambda x: x % 2 == 0, nums))
print(result)
print()

# Filter: Print Numbers Greater Than 50
nums = [20, 55, 80, 15, 60,54,89]
result = list(filter(lambda x: x > 50, nums))
print(result)
print()


from functools import reduce
# Reduce: Sum of Numbers
nums = [1, 2, 3, 4,-7]
result = reduce(lambda x, y: x + y, nums)
print(result)