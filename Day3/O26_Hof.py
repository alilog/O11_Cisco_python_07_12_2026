#illustration 1: Higher-order function that returns a functions
def do_business(val):
    print(f"do_business called with val={val}")
   
    def fun1():
        print(f"Running fun1 with val={val}")
   
    def fun2():
        print(f"Running fun2 with val={val}")

    return fun1 if val > 0 else fun2


res = do_business(10)
print(f"the function returned is [ {res.__name__} ]")
res() # callback
print("=" * 60)


res = do_business(-5)
print(f"the function returned is [ {res.__name__} ]")
res() # callback
print("=" * 60)
print("=" * 60)
print("=" * 60)


# illustration 2: Higher-order function that returns a function with arguments
def do_job(val):
    print(f"do_job called with val={val}")
   
    def task1(a, b):
        print(f"Running task1 with val={val}, a={a}, b={b}")
   
    def task2(*args, **kwargs):
        print(f"Running task2 with val={val}, args={args}, kwargs={kwargs}")
        

    return task1 if val > 0 else task2



res = do_job(10)
res(1, 2) # callback
print("=" * 60)

res = do_job(-5)
res(3, 4, key="value") # callback

print("=" * 60)
print("=" * 60)
print("=" * 60)