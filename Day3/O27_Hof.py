# illustraion 1
def Wrapper(func): # HOF 
    def helper(): # closures
        print(f"Helper call started for function [ {func.__name__} ]")
        func() # callback
        print(f"Helper call ended for function [ {func.__name__} ]")
    return helper


def f1():
    print("Function f1 is running")

def f2():
    print("Function f2 is running")

def f3():
    print("Function f3 is running")

res1 = Wrapper(f1)
print("res1 holding ", res1.__name__)
res2 = Wrapper(f2)
print("res2 holding ", res2.__name__)
res3 = Wrapper(f3)
print("res3 holding ", res3.__name__)
print("=" * 60)
print("=" * 60)


res1() # callback
print("=" * 60)
res2() # callback
print("=" * 60)
res3()
print("=" * 60)
print("=" * 60)
print("=" * 60)


# illustration 2: 

def Wrapper2(func): # HOF 
    def helper2(*args, **kwargs): # closures
        print(f"Helper2 call started for function [ {func.__name__} ]")
        func(*args, **kwargs) # callback
        print(f"Helper2 call ended for function [ {func.__name__} ]")
    return helper2

def f4(a, b):
    print(f"Function f4 is running with arguments: {a}, {b}")

def f5(x):
    print(f"Function f5 is running with argument: {x}")

res4 = Wrapper2(f4)
res5 = Wrapper2(f5)

res4(10, 20)
res4(b=999, a=111)
res5(42)
print("=" * 60)
print("=" * 60)
print("=" * 60)


# illustration 3: HOF with return value
def Wrapper3(func): # HOF
    def helper3(*args, **kwargs): # closures
        print(f"Helper3 call started for function [ {func.__name__} ]")
        result = func(*args, **kwargs) # callback
        print(f"Helper3 call ended for function [ {func.__name__} ]")
        return result
    return helper3

def f6(a, b):
    print(f"Function f6 is running with arguments: {a}, {b}")
    return a + b

res6 = Wrapper3(f6)
result = res6(5, 7)
print(f"Result of res6(5, 7): {result}")
print("=" * 60)
print("=" * 60)
print("=" * 60)


# illustration 4: HOF 

def f7(a, b):
    print(f"Function f7 is running with arguments: {a}, {b}")
    return a + b

print("=" * 60)
print("f7 beoore call ",f7.__name__)
f7 = Wrapper3(f7)
print("f7 after call ",f7.__name__)
res = f7(3, 4)
print("Result of f7(3, 4):", res)
print("=" * 60)
