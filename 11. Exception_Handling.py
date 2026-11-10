# 1. Common Python Exceptions
# ZeroDivisionError -> Divide by zero
# ValueError        -> Wrong data type input
# NameError         -> Undefined variable
# IndexError        -> List index out of range
# FileNotFoundError -> Missing file
# TypeError         -> Invalid operation

# Try: The try block lets you test a block of code for errors.
# Except: The except block lets you handle the error.
# Else: The else block lets you execute code when there is no error.
# Finally: The finally block lets you execute code, regardless of the result of the try - and except blocks.


# 2. Basic Try-Except
try:
    num = int(input("Enter Number: "))
    print(100/num)
except:
    print("Some error occurred")
print()


# 3. Handling an Undefined Variable
try:
    print(x)
except:
    print("An exception occurred")
print()


# 4. Handling Specific and General Exceptions
try:
    print(x)
    print(str)
except NameError:
    print("Variable x is not defined")
except:
    print("Something else went wrong")
print()


# 5. Handling Division by Zero
try:
    a = 10
    b = 0
    c = a / b
except:
    print("Cannot divide by zero")
print()


# 6. Handling Multiple Exceptions
try:
    num = int(input("Enter Number: "))
    print(100/num)
except ZeroDivisionError:
    print("Division by zero")
except ValueError:
    print("Invalid Input")
print()


# 7. Using Finally Block
try:
    print("Processing Transaction")
    amount = int(input())
    if amount > 10000:
        print("Transaction Approved")
except:
    print("Transaction Failed")
finally:
    print("Thank You")
print()


# 8. Bank Withdrawal Using raise
balance = 10000
try:
    amount = float(input("Enter withdrawal amount: "))
    if amount <= 0:
        raise ValueError("Amount must be positive")
    if amount > balance:
        raise Exception("Insufficient Balance")
    balance -= amount
    print("Withdrawal Successful")
    print("Remaining Balance:", balance)
except ValueError as e:
    print(e)
except Exception as e:
    print(e)
print()


# 9. One Except Block for Multiple Exceptions
try:
    num = int(input("Enter number: "))
    result = 100 / num
    print(result)
except (ValueError, ZeroDivisionError):
    print("Invalid operation.")
print()


# 10. Using Else Block
try:
    num = int(input("Enter number: "))
    result = 100 / num
except ZeroDivisionError:
    print("Cannot divide by zero.")
else:
    print("Result:", result)
print()


# 11. Using Finally Block with File Handling
try:
    file = open("test.txt")
    data = file.read()
except FileNotFoundError:
    print("File not found.")
finally:
    print("Program completed.")
print()


# 12. Using Else and Finally Together
try:
    num = int(input("Enter a number: "))
    result = 50 / num
except ZeroDivisionError:
    print("Cannot divide by zero.")
except ValueError:
    print("Enter interger only.")
else:
    print("Result:", result)
finally:
    print("Thank you for using the program.")
print()


# 13. Exception Object
try:
    a = 10 / 0
except ZeroDivisionError as e:
    print("Exception Message:", e)
print()


# 14. Password Validation Using raise
try:
    password = input("Enter password: ")
    if len(password) < 8:
        raise ValueError("Password must contain at least 8 characters")
    print("Valid Password")
except ValueError as e:
    print(e)
print()

# 15. Nested Try-Except
try:
    num = int(input("Enter number: "))
    try:
        result = 100 / num
        print(result)
    except ZeroDivisionError:
        print("Cannot divide by zero.")
except ValueError:
    print("Invalid input.")
print()


# 16. Raising an Exception
age = int(input("Enter Age: "))
if age < 18:
    raise ValueError("Age must be 18 or above")
print("Eligible")
print()


# 17. Student Report Using Exception Handling
roll = int(input("Enter Roll Number: "))
name = input("Enter Name: ")
marks = float(input("Enter Marks: "))
try:
    if marks < 0 or marks > 100:
        raise ValueError("Marks should be between 0 and 100")
    if marks >= 75:
        grade = "A"
    elif marks >= 60:
        grade = "B"
    elif marks >= 40:
        grade = "C"
    else:
        grade = "F"
except ValueError as e:
    print("Error:", e)
else:
    print("\nStudent Report")
    print("Roll No :", roll)
    print("Name :", name)
    print("Marks :", marks)
    print("Grade :", grade)
finally:
    print("Record Processing Completed")
print()
