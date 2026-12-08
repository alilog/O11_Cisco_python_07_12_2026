t1 = tuple(i for i in range(10,101,10)) # converting generator to tuple

print("t1:", t1)
print("=" * 60)
# indexing and slicing in tuple
print("First element of t1:", t1[0])
print("Last element of t1:", t1[-1])
print("Elements from index 2 to 5:", t1[2:6])
print("Every second element of t1:", t1[::2])
print("Reversed t1:", t1[::-1])
print("=" * 60)

# tuple unpacking
a, b, *rest = t1
print("a:", a)
print("b:", b)
print("rest:", rest)
print("=" * 60)

# nested tuples
t2 = (1, 2, (3, 4), 5)
print("t2:", t2)
print("Accessing nested element t2[2][1]:", t2[2][1])
print("=" * 60)

# tuple concatenation and repetition
t3 = t1 + t2
t4 = t2 * 2
print("t3 (concatenation of t1 and t2):", t3)
print("t4 (repetition of t2):", t4)
print("=" * 60)

# membership testing
print("Is 20 in t1?", 20 in t1)
print("Is 200 in t1?", 200 in t1)
print("=" * 60)

# tuple methods
print("Count of 20 in t1:", t1.count(20))
print("Index of 20 in t1:", t1.index(20))
print("=" * 60)

# iterating over tuple
print("Iterating over t1:")
for item in t1:
    print(item, end="\t")
print()
print("=" * 60)