def my_function_with_args(a, b):
    '''
    This function takes two arguments a and b and prints their values.
    '''
    print("a", a)
    print("b", b)
    print("=" * 60)
    return a + b

my_function_with_args(10, 20) # positional arguments
my_function_with_args(a=30, b=40) # keyword arguments
my_function_with_args(b=50, a=60) # keyword arguments with different order

# docstring
print("Docstring of my_function_with_args:", my_function_with_args.__doc__)
print("=" * 60)
# use help to display the docstring and function signature
print(help(my_function_with_args))

print("=" * 60)

def my_function_with_default_args(a, b=10):
    '''
    This function takes two arguments a and b, with b having a default value of 10, and prints their values.
    '''
    print("a", a)
    print("b", b)
    print("=" * 60)
    return a + b


print(my_function_with_default_args(5)) # using default value for b
print(my_function_with_default_args(5, 15)) # overriding default value for b
print("=" * 60)


def my_function_with_variable_args(a, *args):
    '''
    This function takes one required argument a and any number of additional positional arguments, and prints their values.
    '''
    print("a", a)
    print("args", args)
    print("=" * 60)
    return a + sum(args)

print(my_function_with_variable_args(5)) # only required argument
print(my_function_with_variable_args(5, 10, 15,20,25)) # required argument with additional positional arguments
print("=" * 60)

def my_function_with_keyword_args(a, **kwargs): # kwds : additional keyword arguments
    '''
    This function takes one required argument a and any number of additional keyword arguments, and prints their values.
    '''
    print("a", a)
    print("kwargs", kwargs)
    print("=" * 60)
    return a + sum(kwargs.values())

print(my_function_with_keyword_args(5)) # only required argument
print(my_function_with_keyword_args(5, b=10, c=15)) # required argument with additional keyword arguments
print("=" * 60)

# function with positional, variable, and keyword arguments
def my_function_with_all_args(a, *args, **kwargs):
    '''
    This function takes one required argument a, any number of additional positional arguments, and any number of additional keyword arguments, and prints their values.
    '''
    print("a", a)
    print("args", args)
    print("kwargs", kwargs)
    print("=" * 60)
    return a + sum(args) + sum(kwargs.values())

print(my_function_with_all_args(5)) # only required argument
print(my_function_with_all_args(5, 10, 15, b=20, c=25)) # required argument with additional positional and keyword arguments
print("=" * 60) 