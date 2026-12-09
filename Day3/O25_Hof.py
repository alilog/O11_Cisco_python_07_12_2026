# illustration 1
def do_job(fn): # HOF : Higher Order Function
    print("Starting the job...")
    fn() # Callback 
    print("Job done.")
    print("="*60)

def my_task():
    print("Performing my task...")

def another_task():
    print("Performing another task...")

do_job(my_task)
do_job(another_task)
do_job(lambda: print("Performing an inline task..."))
_var = 1000
do_job(lambda: print(f"Performing a task with _var = {_var}"))

# =================================================================
print("="*60)
print("="*60)
print("="*60)
print("="*60)

# illustration 2
def do_business(fn,*args,**kwargs): # HOF : Higher Order Function
    print("Starting the business...")
    print(f"Arguments received: args= [ {args} ], kwargs= [ {kwargs} ] for function [ {fn.__name__} ]")
    fn(*args,**kwargs) # Callback with arguments
    print("Business done.")
    print("="*60)

def my_business_task(name, revenue):
    print(f"Running business task for {name} with revenue {revenue}")

def fun(a,b):
    print(f"Running fun with a={a} and b={b}")

def fun1(a,b,c,d):
    print(f"Running fun1 with a={a}, b={b}, c={c}, d={d}")

do_business(fun, 10, 20)
do_business(fun1, 1, 2, d=3, c=4)
do_business(my_business_task, "Company A", revenue=100000)
do_business(lambda name, revenue: print(f"Running inline business task for {name} with revenue {revenue}"), "Company B", revenue=200000)

print("="*60)
print("="*60)
print("="*60)
print("="*60)

# illustration 3
def do_project(fn,*args,**kwargs): # HOF : Higher Order Function
    print("Starting the project...")
    print(f"Arguments received: args= [ {args} ], kwargs= [ {kwargs} ] for function [ {fn.__name__} ]")
    result =fn(*args,**kwargs) # Callback with arguments
    print("Project done.")
    print("="*60)
    return result

def my_project_task(name, revenue):
    print(f"Running project task for {name} with revenue {revenue}")
    return f"Result for {name}"

result = do_project(my_project_task, "Project A", revenue=50000)
print(f"Received result: {result}")

result = do_project(lambda name, revenue: f"Inline project result for {name} with revenue {revenue}", "Project B", revenue=75000)
print(f"Received result: {result}") 