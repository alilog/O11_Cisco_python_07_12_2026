'''
Tuples in Python
- Tuples are immutable sequences.
- Tuples can store heterogeneous data types.
- Tuples support indexing, slicing, and iteration.
- Tuples are generally more memory efficient than lists.
'''

t1 = (1, 2, 3) 
t2 = 1,2
t3 = 1,
t4 = tuple([1, 2, 3]) 
t5 = tuple(range(1, 4))
t6 = tuple()
t7 = ()

print("Type of t1:", type(t1), f"t1 value: {t1}")
print("Type of t2:", type(t2), f"t2 value: {t2}")
print("Type of t3:", type(t3), f"t3 value: {t3}")
print("Type of t4:", type(t4), f"t4 value: {t4}")
print("Type of t5:", type(t5), f"t5 value: {t5}")
print("Type of t6:", type(t6), f"t6 value: {t6}")
print("Type of t7:", type(t7), f"t7 value: {t7}")
print("=" * 60)

t1 = (i for i in range(10,101,10)) # generator expression, not a tuple
print(t1, f"t1 type: {type(t1)}")
t2 = tuple(i for i in range(10,101,10)) # converting generator to tuple
print(t2, f"t2 type: {type(t2)}")

print("=" * 60)
print("Count of 20 in t2:",t2.count(20))
print("Index of 20 in t2:",t2.index(20))

print("=" * 60)
print("Iterating over t2:")
for item in t2:
    print(item, end="\t")
print()

print("=" * 60)
# special tuple creatiion
t8 = (1, 2) * 3  # repetition
t9 = ("a", "b") + ("c", "d")  # concatenation
print("t8:", t8)
print("t9:", t9)
print("=" * 60)
