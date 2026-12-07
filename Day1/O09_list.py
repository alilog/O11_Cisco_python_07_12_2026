# list of tuples of 7 products with their name and price , and the products are the one used by girls for beutifying themselves
from pprint import pprint


products = [
    ("Lipstick", 15),
    ("Foundation", 30),
    ("Mascara", 20),
    ("Blush", 25),
    ("Eyeliner", 10),
    ("Nail Polish", 12),
    ("Perfume", 50)
]

l1 = [10,30,50,5,25,20,15]

# sorting the list l1 in ascending order
l1.sort() # inplace sort
print("List l1 after sorting in ascending order:", l1)

# sorting the list l1 in descending order
l1.sort(reverse=True)
print("List l1 after sorting in descending order:", l1)

l2 = [10,30,50,5,25,20,15]
l3 = sorted(l2)
print("List l3 after sorting l2 in ascending order:", l3)
print("List l2 after sorting in ascending order remains unchanged:", l2)
print("l2 is l3:", l2 is l3)
print("id(l2):", id(l2))
print("id(l3):", id(l3))

l4 = sorted(l2, reverse=True)
print("List l4 after sorting l2 in descending order:", l4)
print("l2 is l4:", l2 is l4)
print("="*50)

sorted_products = sorted(products)
print("Original products list:")
pprint(products,width=40) # pretty print the original products list

print("Sorted products in ascending order:")
pprint(sorted_products,width=40) # sorted by default in ascending order


sorted_products_desc = sorted(products, reverse=True)
print("Sorted products in descending order:")
pprint(sorted_products_desc,width=40) # sorted in descending order

def sort_products_helper(product):
    return product[1]  # sort by price

sorted_by_price = sorted(products, key=sort_products_helper)
print("Products sorted by price in ascending order:")
pprint(sorted_by_price, width=40)

sorted_by_price_desc = sorted(products, key=sort_products_helper, reverse=True)
print("Products sorted by price in descending order:")
pprint(sorted_by_price_desc, width=40)

# reversed
reversed_products = list(reversed(products))
print("Products in reversed order:")
pprint(reversed_products, width=40)

