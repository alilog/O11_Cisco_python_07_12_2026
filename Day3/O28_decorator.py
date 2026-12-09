import time
'''
This script demonstrates the use of decorators in Python.
What is a decorator in Python? A decorator is a function that takes another function as an argument, adds some functionality to it, and returns a new function with the added functionality.
Decorators are commonly used for logging, timing, authentication, and other cross-cutting concerns.
'''

def CalculateTime(func):
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        print(f"Execution time for function [ {func.__name__} ]: {end_time - start_time} seconds")
        return result
    return wrapper

def f8(a, b):
    time.sleep(0.5)  # Simulate some processing time
    print(f"Function f8 is running with arguments: {a}, {b}")
    return a + b

def f9(x):
    time.sleep(0.3)  # Simulate some processing time
    print(f"Function f9 is running with argument: {x}")
    return x * 2

f8 = CalculateTime(f8)
f9 = CalculateTime(f9)

res = f8(10, 20)
print(f"Result of f8(10, 20): {res}")
print("=" * 60)
res = f9(5)
print(f"Result of f9(5): {res}")
print("=" * 60)


# illustration 2: Using decorator syntax

@CalculateTime # Applying the CalculateTime decorator to f10 : f10 = CalculateTime(f10)
def f10(a, b):
    time.sleep(0.4)  # Simulate some processing time
    print(f"Function f10 is running with arguments: {a}, {b}")
    return a * b

@CalculateTime # decorator for f11 : f11 = CalculateTime(f11)
def f11(x):
    time.sleep(0.2)  # Simulate some processing time
    print(f"Function f11 is running with argument: {x}")
    return x + 5


res = f10(3, 4)
print(f"Result of f10(3, 4): {res}")
print("=" * 60)
res = f11(7)
print(f"Result of f11(7): {res}")
print("=" * 60)