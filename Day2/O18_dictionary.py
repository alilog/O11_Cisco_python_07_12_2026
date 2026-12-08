'''
Dictionaries in Python
- Dictionaries are mutable mappings of key-value pairs.
- Keys must be unique and immutable.
- Values can be of any data type.
- Dictionaries support key-based access, addition, and deletion.
- Dictionaries are unordered in versions before Python 3.7 and ordered in Python 3.7 and later.
'''

# Creating dictionaries
d1 = {"name": "Alice", "age": 25, "city": "New York"}
d2 = dict(name="Bob", age=30, city="Los Angeles")
d3 = dict([("name", "Charlie"), ("age", 35), ("city", "Chicago")])
d4 = dict(zip(["name", "age", "city"], ["David", 40, "Houston"]))
d5 = {}  # empty dictionary
d6 = dict()
d7 = dict.fromkeys(["name", "age", "city"], "Unknown")
d8 = {}.fromkeys(["name", "age", "city"], "Unknown")
d9 = dict.fromkeys(["name", "age", "city"])

# keys for dictionary should be unique and immutable
d10 = {("name", "age", "city"): "Unknown"}  # tuple as key (immutable)
try:
    d11 = {["name", "age", "city"]: "Unknown"}  # list as key (mutable, will raise TypeError)
except TypeError as e:
    print("Error creating d11:", e)

print("d1:", d1)
print("d2:", d2)
print("d3:", d3)
print("d4:", d4)
print("d5:", d5)
print("d6:", d6)
print("d7:", d7)
print("d8:", d8)
print("d9:", d9)
print("d10:", d10)

print("="* 60)
# Accessing dictionary values
my_dict = {"name": "Alice", "age": 25, "city": "New York"}
print("my_dict['name']:", my_dict["name"])
print("my_dict.get('age'):", my_dict.get("age"))
print("my_dict.get('country', 'Unknown'):", my_dict.get("country", "Unknown"))
print("my_dict.get('continent', 'Unknown'):", my_dict.get("continent"))
try:
    print("my_dict['continent']:", my_dict["continent"])
except KeyError as e:
    print("Error accessing 'continent':", e)
# The above line will raise KeyError, so we should comment it out or handle it
# print("my_dict['continent']:", my_dict["continent"])





