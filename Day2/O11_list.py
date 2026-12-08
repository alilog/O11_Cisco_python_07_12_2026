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

pprint(products, width=50)
print("=" * 50)

for prod in products:
    print(*prod,sep="\t\t:\t")
print("=" * 50)

prices = []
for prod in products:
    prices.append(prod[1])
print(prices)

total_price = sum(prices)
print("Total Price:", total_price)
print("=" * 50)

def get_price(prod):
    return prod[1]

index = 1
prices_new_map=map(get_price, products)
print("type of prices_new_map:", type(prices_new_map),sep="\t:\t")
print("_" * 50)

for price in prices_new_map:
    print(price, end="\t")
print()
print("=" * 50)

index = 0
product_coumn = list(map(lambda prod: prod[index], products))
print("Product Column:", product_coumn)
index = 1
price_column = list(map(lambda prod: prod[index], products))
print("Price Column:", price_column)

print("=" * 50)

threshold_price = 20
expensive_products = []
for prod in products:
    if prod[1] > threshold_price:
        expensive_products.append(prod)

print("Expensive Products:", expensive_products)
print("=" * 50)

def is_expensive(prod):
    return prod[1] > 25

expensive_products_new = filter(is_expensive, products)
print("type of expensive_products_new:", type(expensive_products_new),sep="\t:\t")
print("Expensive Products (New):", list(expensive_products_new))
print("=" * 50)

def get_product_price(prod):
    return prod[1]

def is_costly(prod):
    return prod[1] > 25

costly_prices = list(map(get_product_price, filter(is_costly, products)))
print("Costly Prices:", costly_prices)
print("Total Costly Prices:", sum(costly_prices))
print("=" * 50)