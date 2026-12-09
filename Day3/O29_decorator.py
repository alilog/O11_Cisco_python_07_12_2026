import time
def Logger(author, department):
    def Inner(func):
        def InnerMost(*args, **kwargs):
            print(f"Author: {author}, Department: {department} for [{func.__name__}]")
            start_time = time.time()
            result = func(*args, **kwargs)
            end_time = time.time()
            print(f"Execution time for function [ {func.__name__} ]: {end_time - start_time} seconds")
            return result
        return InnerMost
    return Inner


@Logger(author="Ali", department="IT")
def f12(a, b):
    time.sleep(0.3)  # Simulate some processing time
    print(f"Function f12 is running with arguments: {a}, {b}")
    return a - b

res = f12(10, 5)
print(f"Result of f12(10, 5): {res}")
