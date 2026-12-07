'''
list operation removing elements
'''

l1 = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]

print("Original list l1:", l1)

# removing elements using pop()
removed_element = l1.pop() # removes the last element by default
print("Removed element:", removed_element)
print("List l1 after pop:", l1)

# removing elements using pop(index)
removed_element_at_index = l1.pop(2) # removes the element at index 2
print("Removed element at index 2:", removed_element_at_index)
print("List l1 after pop at index 2:", l1)

l2 = []
try:
    l2.pop() # trying to pop from an empty list will raise an IndexError
except IndexError as e:
    print("Error:", e)
else:
    print("Else : Pop operation successful")
finally:
    print("Finally : List l2 after pop:", l2)

l1.remove(40) # removes the first occurrence of 40
print("List l1 after removing 40:", l1)

# trying to remove an element not in the list
try:
    l1.remove(200)
except ValueError as e:
    print("Error:", e)
else:
    print("Else : Remove operation successful")
finally:
    print("Finally : List l1 after remove operation:", l1)

x = 60
if x in l1:
    l1.remove(x)
    print(f"List l1 after removing {x}:", l1)
else:
    print(f"{x} not found in list l1")

l1 = [10]
if l1:
    print("List l1 is not empty",l1)
else:
    print("List l1 is empty",l1)

del l1

try:
    print("Final list l1:", l1)
except NameError as e:
    print("Error:", e)
else:
    print("Else : List l1 exists")