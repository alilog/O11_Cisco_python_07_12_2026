# let us have a a list of temperatures in celsius
temperatures_celsius = [0, 10, 20, 30, 40]
# formula to convert celsius to fahrenheit: F = (C * 9/5) + 32

celsius_to_fahrenheit = {c: (c * 1.8) + 32 for c in temperatures_celsius} # dictionary comprehension
print(celsius_to_fahrenheit)

ascii_to_alphabet = {i: chr(i) for i in range(65, 91)} # dictionary comprehension for A-Z
print(ascii_to_alphabet)
print("67 = ", ascii_to_alphabet[67])
print("65 = ", ascii_to_alphabet[65])
print("90 = ", ascii_to_alphabet[90])

# change the value of ascii_to_alphabet for a specific key
ascii_to_alphabet[65] = 'Alpha'
ascii_to_alphabet[66] = 'Beta'
ascii_to_alphabet[67] = 'Gamma'
print(ascii_to_alphabet)
print("=" * 60)
# add a new key-value pair to the dictionary
ascii_to_alphabet[97] = 'a'
ascii_to_alphabet[98] = 'b'
ascii_to_alphabet[98] = 'b'
print(ascii_to_alphabet)
print("=" * 60)

# remove a key-value pair from the dictionary
ascii_to_alphabet.pop(97, None)  # remove key 97 if it exists
ascii_to_alphabet.pop(98, None)  # remove key 98 if it exists
print("The value for key released 99 is ", ascii_to_alphabet.pop(99, None))
print(ascii_to_alphabet)
print("Popitem",ascii_to_alphabet.popitem())
print("Popitem",ascii_to_alphabet.popitem())
print("Popitem",ascii_to_alphabet.popitem())
print(ascii_to_alphabet)
print("=" * 60)

# merge two dictionaries
d1 = {1: 'one', 2: 'two'}
d2 = {3: 'three', 4: 'four'}
merged_dict = {**d1, **d2}
print(merged_dict)
print("=" * 60)

d3 = {5: 'five', 6: 'six'}
d4 = {7: 'seven', 8: 'eight'}
d3.update(d4)
print(d3)

d_squares = {x: x**2 for x in range(1, 11)}
print(d_squares)
print("=" * 60)
for item in d_squares.items(): # returns tuple of (key, value)
    print(item)
print("=" * 60)
for item in d_squares: # returns the keys
    print(item)
print("=" * 60)
for item in d_squares.keys(): # returns the keys
    print(item)
print("=" * 60)
for item in d_squares.values(): # returns the values
    print(item)
print("=" * 60)
for key, value in d_squares.items():
    print(f"Key: {key}, Value: {value}")
print("=" * 60)