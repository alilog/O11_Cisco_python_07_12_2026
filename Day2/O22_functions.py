def my_function() -> None:
    print("Hello from my_function")

my_function()
print("="*60)
print(my_function())
print("="*60)

def my_function_with_return() -> str:
    return "Hello from my_function_with_return"

print("="*60)
print("returned value",my_function_with_return(),sep="\t:\t")

print("="*60)
def my_function_multiple_returns(): # the function returns a generator
    print("1. Insides function")
    yield 100
    print("2. Insides function")
    yield 200
    print("3. Insides function")
    yield 300

ret_val = my_function_multiple_returns()
print("type of ret_val", type(ret_val))
print("ret_val", ret_val.__next__()) # __next__ is called dunder
print("ret_val", next(ret_val)) # next is the built-in function to get the next item from the generator
print("ret_val", next(ret_val)) # getting the last item from the generator
# trying to get next item from the generator will raise StopIteration
try:
    print("ret_val", next(ret_val))
except StopIteration:
    print("No more items in the generator")
print("="*60)

def fib(n):
    a, b = 0, 1
    for _ in range(n):
        yield a
        a, b = b, a + b

print("="*60)
for val in fib(10):
    print("fib value", val)
print("="*60)

# funtions with multiple return values
def my_function_multiple_returns_values():
    return 1, 2, 3

ret_val = my_function_multiple_returns_values()
print("type of ret_val", type(ret_val))
print("ret_val", ret_val)
a, b, c = my_function_multiple_returns_values()
print("a", a)
print("b", b)
print("c", c)
print("="*60)
# return a namedtuple
from collections import namedtuple

def my_function_namedtuple():
    MyTuple = namedtuple("MyTuple", ["x", "y", "z"])
    return MyTuple(1, 2, 3)

ret_val = my_function_namedtuple()
print("type of ret_val", type(ret_val))
print("ret_val", ret_val)
print("x", ret_val.x)
print("y", ret_val.y)
print("z", ret_val.z)
print("="*60)