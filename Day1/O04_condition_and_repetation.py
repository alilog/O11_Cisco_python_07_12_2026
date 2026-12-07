'''
Condition and Repetition in Python
Conditional statements and loops in Python.
1. Conditional Statements
   - if statement
   - if-else statement
   - if-elif-else statement
2. Loops
   - for loop
   - while loop
'''

# Conditional Statements Examples
# if statement example
from django.conf.locale import pl


x = 10
if x > 5:
    print("x is greater than 5")

# if-else statement example
y = 3
if y % 2 == 0:
    print("y is even")
else:
    print("y is odd")

# if-elif-else statement example
z = 0
if z > 0:
    print("z is positive")
elif z < 0:
    print("z is negative")
else:
    print("z is zero")

# or we can also use paranthesis for if statement
a = 7
if (a > 5):
    print("a is greater than 5")    


print("=" * 60)

# Loops Examples
# for loop example
for i in range(5): # loop from 0 to 4
    print("i:", i)

# while loop example
j = 0
while j < 5:
    print("j:", j)
    j += 1
print("=" * 60)

# along with indexing
for index, value in enumerate(range(5)):
    print("index:", index, "value:", value)
print("=" * 60)

# index with a start
for index, value in enumerate(range(5), start=1):
    print("index:", index, "value:", value)
print("=" * 60)

# break and continue example
for i in range(5):
    if i == 3:
        break
    print("i:", i)
print("=" * 60)

for i in range(5):
    if i == 3:
        continue
    print("i:", i)
print("=" * 60)

# else with for loop example
for i in range(5):
    print("i:", i)
    if i == 3:
        break
else:
    print("Loop completed without break")
print("=" * 60)

indian_cricket_players = ["Sachin Tendulkar", "Virat Kohli", "MS Dhoni", "Rohit Sharma"]
for player in indian_cricket_players:
    if player == "MS Dhoni":
        break
    print("Drug test done to Player: [ ", player, " ]")
    
else:
    print("All players have undergone the drug test")
print("=" * 60)


# else with while loop example
x = 15
y = 50
# find GCD
while x != y:
    if x > y:
        x -= y
    if y>x:
        y -= x
else:
    print("GCD is:", x)