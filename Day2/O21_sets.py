'''
What is a set in Python?

A set is an unordered collection of unique elements. 
It is mutable, meaning you can add or remove elements, 
but it does not allow duplicate values. 
Sets are commonly used for membership testing, eliminating duplicate entries, and performing mathematical set operations like union, intersection, and difference.
Members of the set must be immutable types, such as numbers, strings, or tuples.
'''

l1 = [1, 2, 2, 3, 4, 4, 5] # mutable
t1 = (1, 2, 2, 3, 4, 4, 5) # immutable
s1 = str("sachin") # immutable
set1 = {1, 2, 2, 3, 4, 4, 5} # mutable, unique elements only
print(set1)  # Output: {1, 2, 3, 4, 5}

# Adding and removing elements from a set
set1.add(6)
set1.update([7, 8])
print(set1)  # Output: {1, 2, 3, 4, 5, 6, 7, 8}
set1.remove(7)
print(set1)  # Output: {1, 2, 3, 4, 5, 6, 8     }
set1.remove(3)
print(set1)  # Output: {1, 2, 4, 5, 6}
set1.discard(4)
print(set1)  # Output: {1, 2, 5, 6}
set1.pop()
print(set1)  # Output: {2, 5, 6} (or similar, as pop removes an arbitrary element)
set1.pop()
print(set1)  # Output: {2, 5} (or similar, as pop removes an arbitrary element)

set2 = {4, 5, 6, 7}
set3 = set()
set4 = {x**2 for x in range(5)}  # Output: {0, 1, 4, 9, 16} : set comprehension
print(set4)  # Output: {0, 1, 4, 9, 16}

set5 = {1,t1,s1}
print(set5)  # Output: {1, (1, 2, 2, 3, 4, 4, 5), 'sachin'}
frozenset1 = frozenset([1, 2, 3])
print(frozenset1)  # Output: frozenset({1, 2, 3})
set6 = {1,frozenset({1,2}),t1}
print(set6)  # Output: {1, frozenset({1, 2}), (1, 2, 2, 3, 4, 4, 5)}

# Set operations
A = {1, 2, 3,4, 5}
B = {4, 5, 6, 7,8}
print("A",A , sep="\t:\t")
print("B",B , sep="\t:\t")
print("A union B A | B", A | B, sep="\t:\t")  # Output: {1, 2, 3, 4, 5, 6, 7, 8}
print("A union B A.union(B)", A.union(B), sep="\t:\t")  # Output: {1, 2, 3, 4, 5, 6, 7, 8}
print("A intersection B A & B", A & B, sep="\t:\t")  # Output: {4, 5}
print("A intersection B A.intersection(B)", A.intersection(B), sep="\t:\t")  # Output: {4, 5}
print("A difference B A - B", A - B, sep="\t:\t")  # Output: {1, 2, 3}
print("A difference B A.difference(B)", A.difference(B), sep="\t:\t")  # Output: {1, 2, 3}
print("B difference A B - A", B - A, sep="\t:\t")  # Output: {6, 7, 8}
print("B difference A B.difference(A)", B.difference(A), sep="\t:\t")  # Output: {6, 7, 8}
print("A symmetric difference B A ^ B", A ^ B, sep="\t:\t")  # Output: {1, 2, 3, 6, 7, 8}
print("A symmetric difference B A.symmetric_difference(B)", A.symmetric_difference(B), sep="\t:\t")  # Output: {1, 2, 3, 6, 7, 8}
print("A subset of B A <= B", A <= B, sep="\t:\t")  # Output: False
print("A superset of B A >= B", A >= B, sep="\t:\t")  # Output: False
print("A proper subset of B A < B", A < B, sep="\t:\t")  # Output: False
print("A proper superset of B A > B", A > B, sep="\t:\t")  # Output: False


print("Frozen set operations")
A = frozenset({1,2,3,4,5})
B = frozenset({4,5,6,7,8})
print("A",A , sep="\t:\t")
print("B",B , sep="\t:\t")
print("A union B A | B", A | B, sep="\t:\t")  # Output: frozenset({1, 2, 3, 4, 5, 6, 7, 8})
print("A union B A.union(B)", A.union(B), sep="\t:\t")  # Output: frozenset({1, 2, 3, 4, 5, 6, 7, 8})
print("A intersection B A & B", A & B, sep="\t:\t")  # Output: frozenset({4, 5})
print("A intersection B A.intersection(B)", A.intersection(B), sep="\t:\t")  # Output: frozenset({4, 5})
print("A difference B A - B", A - B, sep="\t:\t")  # Output: frozenset({1, 2, 3})
print("A difference B A.difference(B)", A.difference(B), sep="\t:\t")  # Output: frozenset({1, 2, 3})
print("B difference A B - A", B - A, sep="\t:\t")  # Output: frozenset({6, 7, 8})
print("B difference A B.difference(A)", B.difference(A), sep="\t:\t")  # Output: frozenset({6, 7, 8})
print("A symmetric difference B A ^ B", A ^ B, sep="\t:\t")  # Output: frozenset({1, 2, 3, 6, 7, 8})
print("A symmetric difference B A.symmetric_difference(B)", A.symmetric_difference(B), sep="\t:\t")  # Output: frozenset({1, 2, 3, 6, 7, 8})

# set shallow copy and deep copy
set7 = {1, 2, 3}
set8 = set7.copy()  # Shallow copy
print("set7", set7, sep="\t:\t")
print("set8", set8, sep="\t:\t")
set7.add(4)
print("After adding 4 to set7")
print("set7", set7, sep="\t:\t")
print("set8", set8, sep="\t:\t")  # set8 remains unchanged

# Deep copy example with nested sets
import copy
set9 = {1, 2, 3, frozenset({4, 5})}
set10 = copy.deepcopy(set9)
print("set9", set9, sep="\t:\t")
print("set10", set10, sep="\t:\t")
set9.add(6)
print("After adding 6 to set9")
print("set9", set9, sep="\t:\t")
print("set10", set10, sep="\t:\t")  # set10 remains unchanged


