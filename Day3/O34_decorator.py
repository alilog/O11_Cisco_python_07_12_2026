
import time

class CalculateTime:
    def __init__(self, func):
        self.func = func

    def __call__(self, *args, **kwargs):
        print(f"Class DecoratorStarting execution of function [ {self.func.__name__} ]")
        start_time = time.time()
        result = self.func(*args, **kwargs)
        end_time = time.time()
        print(f"Execution time for function [ {self.func.__name__} ]: {end_time - start_time} seconds")
        return result
   

@CalculateTime 
def f10(a, b):
    time.sleep(0.4)  
    print(f"Function f10 is running with arguments: {a}, {b}")
    return a * b

@CalculateTime 
def f11(x):
    time.sleep(0.2)  
    print(f"Function f11 is running with argument: {x}")
    return x + 5


res = f10(3, 4)
print(f"Result of f10(3, 4): {res}")
print("=" * 60)
res = f11(7)
print(f"Result of f11(7): {res}")
print("=" * 60)