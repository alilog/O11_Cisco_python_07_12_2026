def target_fun(x,y,z, a, b):
    print("x", x)
    print("y", y)
    print("z", z)
    print("a", a)
    print("b", b)
    print("_" * 60)


def wrapper_fun(*args, **kwargs):
    print("Apple")
    target_fun(*args, **kwargs)
    print("Orange")
    print("=" * 60)


wrapper_fun(1, 2, 3, a=4, b=5)


def target_fun_new(fn,x,y,z, a, b):
    print("Pine")
    fn(x, y, z, a, b) # callback
    print("Grapes")
    print("_" * 60)


def wrapper_fun_new(fn,*args, **kwargs):
    print("Apple")
    target_fun_new(fn, *args, **kwargs)
    print("Orange")
    print("=" * 60)


def fun1(*args,**kwargs):
    print("fun1 args", args)
    print("fun1 kwargs", kwargs)

wrapper_fun_new(fun1, 1, 2, 3, a=4, b=5)