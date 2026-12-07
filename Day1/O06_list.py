'''
What is a list in Python?
1. A list is a collection of items in a particular order.
2. Lists are mutable.
3. Lists can contain elements of different data types.
4. Lists are indexed and can be sliced.
'''

# Example of a list
# ways to create a list
l1 = [1, 2, 3, 4, 5]
l2 = ["apple", "banana", "cherry"]
l3 = [1, "apple", 3.14, True]
l4 = list(range(1, 6))  
l5 = list()
l6 = []

print("type of l1:", type(l1), "value:", l1)
print("type of l2:", type(l2), "value:", l2)
print("type of l3:", type(l3), "value:", l3)
print("type of l4:", type(l4), "value:", l4)
print("type of l5:", type(l5), "value:", l5)
print("type of l6:", type(l6), "value:", l6)

# Accessing elements of a list
print("First element of l1 => l1[0]:", l1[0])
print("Last element of l1 => l1[-1]:", l1[-1])
print("Slicing l1 from index 1 to 3 => l1[1:4]:", l1[1:4])
print("=" * 60)

l1 = list(range(10,101,10)) # l1 = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
print("l1:", l1) # prints the entire list l1
print("l1[:3]:", l1[:3]) # [10, 20, 30]
print("l1[3:]:", l1[3:]) # [40, 50, 60, 70, 80, 90, 100]
print("l1[::2]:", l1[::2]) # [10, 30, 50, 70, 90]
print("l1[1::2]:", l1[1::2]) # [20, 40, 60, 80, 100]
print("l1[-5:-1] =>", l1[-5:-1]) # [60, 70, 80, 90]
print("l1[-5:-1:-1] =>", l1[-5:-1:-1]) 
print("l1[-1:-5:-1] =>", l1[-1:-5:-1]) 
print("li[::-1]",l1[::-1])
print("_" * 60) # separator line


cricketers = ["Sachin Tendulkar", "Virat Kohli", "MS Dhoni", "Ricky Ponting", "Brian Lara"] # list of famous cricketers
# modification
cricketers[1] = "Rohit Sharma" # modifying the second element
print("Modified cricketers list:", cricketers) # prints the modified list

# adding elements to the list
cricketers.append("Jacques Kallis") # adding at the end
print("After appending:", cricketers) # prints the list after appending

cricketers.insert(2, "Kumar Sangakkara") # adding at index 2
print("After inserting at index 2:", cricketers) # prints the list after inserting

cricketers.extend(["AB de Villiers", "Shane Warne"]) # adding multiple elements at the end
print("After extending the list:", cricketers) # prints the list after extending

# concetanation 
cricketers2 = ["Chris Gayle", "Kane Williamson"]
concatenated_list = cricketers + cricketers2
print("After concatenation:", concatenated_list) # prints the concatenated list
