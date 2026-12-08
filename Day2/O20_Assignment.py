'''
create a dictionary with tuples as keys, which comprises (name,city) 

take 2 keys as input from the user and print the corresponding values from the dictionary
'''

data = {
    ('Alice', 'New York'): 25,
    ('Bob', 'Los Angeles'): 30,
    ('Charlie', 'Chicago'): 35,
    ('David', 'Houston'): 40,
    ('Eve', 'Phoenix'): 45
}

key1 ="Alice"
key2 = "New York"


'''
2. Assignment 2
Create 2 dictionaries and merge them into a single dictionary using dictionary unpacking.
1st dictionary: d1 = {1:1,2:4,3:9,4:16}
2nd dictionary: d2 = {4:16, 5:25,6:36,7:49,8:64}

'''
d1 = {1:1,2:4,3:9,4:16}
d2 = {4:16, 5:25,6:36,7:49,8:64}
merged_dict = {**d1, **d2}
print(merged_dict)

# Assignment 1: Print the value for the given tuple key
print(data.get((key1, key2)))   