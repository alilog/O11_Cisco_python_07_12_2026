'''
This script demonstrates the use of exception handling in Python.
Exception handling allows you to gracefully handle runtime errors and take appropriate actions.
Common exceptions include ValueError, TypeError, ZeroDivisionError, and FileNotFoundError.

Topics covered:
- try-except blocks
- else and finally clauses
- Raising exceptions
- Custom exception classes
'''

# illustration 1 : Handling ZeroDivisionError
a = 10
b = 0
try:
    result = a / b
except ZeroDivisionError as e:
    print(f"Exception : Caught an exception: {e}")
else:
    print(f"Else : Result: {result}")
finally:
    print("Finally : End of illustration 1")

# illustration 2 : Handling ValueError
try:
    value = int("abc")
except ValueError as e:
    print(f"Exception : Caught an exception: {e}")
else:
    print(f"Else : Value: {value}")
finally:
    print("Finally : End of illustration 2")

# illustration 3 : Handling TypeError
try:
    result = "string" + 10
except TypeError as e:
    print(f"Exception : Caught an exception: {e}")
else:
    print(f"Else : Result: {result}")
finally:
    print("Finally : End of illustration 3")

# illustration 4 : Handling FileNotFoundError
try:
    with open("non_existent_file.txt", "r") as f:
        content = f.read()
except FileNotFoundError as e:
    print(f"Exception : Caught an exception: {e}")
else:
    print(f"Else : Content: {content}")
finally:
    print("Finally : End of illustration 4")

# Illustration 5 : Raising custom exceptions
class CustomError(Exception):
    pass

try:
    raise CustomError("This is a custom error")
except CustomError as e:
    print(f"Exception : Caught an exception: {e}")
else:
    print("Else : No exception occurred")
finally:
    print("Finally : End of illustration 5")

# illustration 6 : Handling multiple exceptions
try:
    x = int("abc")
    y = 10 / 0
except ValueError as e:
    print(f"Exception : Caught a ValueError: {e}")
except ZeroDivisionError as e:
    print(f"Exception : Caught a ZeroDivisionError: {e}")
else:
    print(f"Else : x: {x}, y: {y}")
finally:
    print("Finally : End of illustration 6")

# illustration 7 : Handling multiple exceptions with a single except block
try:
    x = int("abc")
    y = 10 / 0
except (ValueError, ZeroDivisionError) as e:
    print(f"Exception : Caught an exception: {e}")
else:
    print(f"Else : x: {x}, y: {y}")
finally:
    print("Finally : End of illustration 7")

# illustration 8 : Using finally without except
try:
    print("Trying something that doesn't raise an exception")
finally:
    print("Finally : End of illustration 8")

# illustration 9 : Using multiple except with blocks
try:
    x = int("abc")
    y = 10 / 0
except (ValueError,ZeroDivisionError) as e1:
    print(f"Exception : Caught an exception: {e1}")
except (TypeError,NameError) as e2:
    print(f"Exception : Caught an exception: {e}")
finally:
    print("Finally : End of illustration 9")