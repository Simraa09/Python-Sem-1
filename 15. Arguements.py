# 1. *args - VARIABLE LENGTH POSITIONAL ARGUMENTS
def my_fun(*args):
    print("First argument:", args[0])
    print("Second argument:", args[1])
    print("All arguments:", args)
    print("\n Argument Type is :", type(args))
my_fun(12,23,"jay")
print()


# 2. FIND MAXIMUM VALUE USING *args
def get_max(*num):
    if len(num) == 0:
        return None
    max_num = num[0]
    for n in num:
        if n > max_num:
            max_num = n
    return max_num
print(get_max(3, 12, 32, 9, 21))
print(get_max('arush','Payal','zarina','Yogesh'))
print()


# 3. **kwargs - VARIABLE LENGTH KEYWORD ARGUMENTS
def new_fun(**myvar):
    print("Argument Type is :", type(myvar))
    print("Name:", myvar["name"])
    print("Age:", myvar["age"])
    print("All data:", myvar)
new_fun(name = "Tejas", age = 21, city = "Pune")
print()


# 4. COMBINING REGULAR ARGUMENTS, *args AND **kwargs
def my_function(title, *args, **kwargs):
 print(title)
 print("CR is ",args[0], "\nLR is ",args[1])
 print("Positional arguments:", args)
 print("Keyword arguments:", kwargs)
# my_function("Div B Info", "Vaibhav", "Sonal", age = 25, city = "Pune")
my_function("Div A Info","Chintamani","Bhavya", age = 24, city = "Pune")
print()


# 5. LEGB RULE - VARIABLE SCOPE
# LEGB defines the order in which Python searches for variables.
    # L - Local: Inside the current function.
    # E - Enclosing: Inside the outer function.
    # G - Global: At the module level.
    # B - Built-in: Predefined Python names.
x = "global"
def outer():
    x = "enclosing"
    def inner():
        x = "local"
        print("Inner:", x)
    inner()
    print("Outer:", x)
outer()
print("Global:", x)
print()


# 6. USING GLOBAL KEYWORD
# global allows a function to modify a global variable.
x = "global"
def change_global():
    global x
    x = "modified by global"
change_global()
print(x) 
print()


# 7. USING NONLOCAL KEYWORD
# nonlocal allows an inner function to modify a variable
# defined in its nearest enclosing function.
def outer():
    x = "enclosing"
    #y = 3
    def inner():
        nonlocal x
        x = "modified by nonlocal"
    inner()
    print("Outer:", x)
outer()
print()


# 8. WITHOUT GLOBAL OR NONLOCAL
# Assigning a variable inside a function creates a local variable.
# It does not modify the enclosing or global variable.
x = "global"
def outer():
    x = "enclosing"
    def inner():
        x = "local"
        print("Inner:", x)
    inner()
    print("Outer:", x)
outer()
print("Global:", x)
print()


# 9. NESTED FUNCTION
# A nested function is a function defined inside another function.
# The inner function can access variables from the outer function.
def outer():
    message = "Hello from outer"
    def inner():
        print(message)
    inner()
outer()
print()


# 10. FUNCTION FACTORY
# A function can return another function.
# The returned function can be stored in a variable and called later.
def operation_factory(op):
    def add(a, b): return a + b
    def mul(a, b): return a * b
    if op == "add":
        return add
    else:
        return mul
f = operation_factory("mul")
print(f(3, 4)) 
print()


# 11. PASSING FUNCTION AS AN ARGUMENT
# Functions can be passed as arguments to other functions.
# Such functions are called higher-order functions.
def add(x, y):
    return x + y
def mul(x,y):
    return "Mulipliaction is ", x*y
def calculate(func, x, y):
    return func(x, y)
result = calculate(add, 8, 20)
res = calculate(mul,4,5)
print("Addition is ",result)
print(res)
