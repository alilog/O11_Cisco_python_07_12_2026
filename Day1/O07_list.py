
l1 = [10, 20, 30, 40, 50] # example list
l2 = [60, 70, 80, 90, 100] # another example list

print("l1:", l1)
print("l2:", l2)

# concatenation of lists
l3 = l1 + l2
print("Concatenated list l3:", l3)

l4 = [l1 , l2] # list containing l1 and l2 as elements
print("List containing l1 and l2 as elements l4:", l4)

l4[0][2]=999
print("Modified list l4:", l4)
print("Original l1 after modifying l4:", l1)

# unpacking 
a,b,c,d,e = l1
print("Unpacked values from l1:", a, b, c, d, e)

# unpacking with ignoring some values
f, g, *rest = l2
print("Unpacked values from l2 with rest:", f, g, rest)

f , *middle, h = l2
print("Unpacked values from l2 with middle:", f, middle, h)

l5 = [*l1, *l2] # unpacking l1 and l2 into a new list
print("List l5 after unpacking l1 and l2:", l5)

l6 = l4
print("l6 is l4", l6 is l4,sep="\t:\t")
l6[0][2] = 555
print("Modified list l6:", l6)
print("Original list l4 after modifying l6:", l4)
print("List l6 after assigning from l4:", l6)
print("Original list l1 after all modifications:", l1)

l7 = l4.copy() # shallow copy of l4
print("l7 is l4", l7 is l4,sep="\t:\t")
print("List l7 after shallow copying l4:", l7)
l7[0][2] = 111
print("l1 after modifying l7:", l1)
print("l4 after modifying l7:", l4)

# deep copy of l4
import copy
l8 = copy.deepcopy(l4)
print("l8 is l4", l8 is l4,sep="\t:\t")
print("List l8 after deep copying l4:", l8)
l8[0][2] = 222
print("l1 after modifying l8:", l1)
print("l4 after modifying l8:", l4)
print("l8 after modification:", l8)