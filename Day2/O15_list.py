from sys import getsizeof

max_val = 100000
my_list = [i for i in range(max_val)] # list comprehension
print("type of my_list:", type(my_list))
print("Size of list with", max_val, "elements:", getsizeof(my_list))
print("The sum is", sum(my_list))
print("=" * 60)
gen1 = (i for i in range(max_val)) # generator expression
print("type of gen1:", type(gen1))
print("Size of generator with", max_val, "elements:", getsizeof(gen1))
print("The sum is", sum(gen1))
print("=" * 60)
# generator just does not store all elements in memory at once, instead it generates them on the fly as needed
# generator yields elements one by one, saving memory compared to a list
gen2 = (i for i in range(5)) # another generator expression
print("type of gen2:", type(gen2))
print("1st element of gen2:", next(gen2))
print("2nd element of gen2:", next(gen2))
print("3rd element of gen2:", next(gen2))
print("=" * 60)
print("=" * 60)

'''
Comprehension vs Generator
- List comprehension creates the entire list in memory at once.
- Generator expression generates items one by one, saving memory.
- Use list comprehension when you need all elements at once.
- Use generator expression when you want to iterate over elements lazily.
'''