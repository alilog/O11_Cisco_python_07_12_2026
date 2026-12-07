'''
Python has several types of operators, including:
- Arithmetic operators: +, -, *, /, %, **, //
- Comparison operators: ==, !=, >, <, >=, <=
- Logical operators: and, or, not
- Assignment operators: =, +=, -=, *=, /=, %=, **=, //=
- Bitwise operators: &, |, ^, ~, <<, >>
- Membership operators: in, not in
- Identity operators: is, is not
- ternary operator: <expression1> if <condition> else <expression2>
'''
print("Python Operators".center(50, "="))
print("Arithmetic Operators".center(50, "-"))
a = 10
b = 3
print(f"Addition           : {a} + {b}",f"{a + b}",sep="\t=\t")
print(f"Subtraction        : {a} - {b}",f"{a - b}",sep="\t:\t")
print(f"Multiplication     : {a} * {b}",f"{a * b}",sep="\t:\t")
print(f"True Division      : {a} / {b}",f"{a / b}",sep="\t:\t")
print(f"Modulus            : {a} % {b}",f"{a % b}",sep="\t:\t")
print(f"Exponentiation     : {a} ** {b}",f"{a ** b}",sep="\t:\t")
print(f"Floor Division     : {a} // {b}",f"{a // b}",sep="\t:\t") 
print("_" * 60)

print("Comparison Operators".center(50, "-"))
print(f"{a} == {b}", f"{a == b}", sep="\t:\t")
print(f"{a} != {b}", f"{a != b}", sep="\t:\t")
print(f"{a} > {b}", f"{a > b}", sep="\t:\t")
print(f"{a} < {b}", f"{a < b}", sep="\t:\t")
print(f"{a} >= {b}", f"{a >= b}", sep="\t:\t")
print(f"{a} <= {b}", f"{a <= b}", sep="\t:\t")
print("_" * 60)


print("Logical Operators".center(50, "-"))
print(f"{a} and {b}   ", f"{a and b}", sep="\t:\t")
print(f"{bin(a)} and {bin(b)}", f"{bin(a & b)}", sep="\t:\t")
print(f"{a} or {b}    ", f"{a or b}", sep="\t:\t")
print(f"not {a}       ", f"{not a}", sep="\t:\t")
print(f"a = {a}  b = {b}")
print("a > 5 and b < 5", ":", a > 5 and b < 5, sep="\t")
print("a > 5 or b < 5", ":", a > 5 or b < 5, sep="\t")
print("not (a > 5)", ":", not (a > 5), sep="\t")
print("_" * 60)


print("Bitwise Operators".center(50, "-"))
print(f"{a} & {b}", f"{a & b}", sep="\t:\t")
print(f"{a} | {b}", f"{a | b}", sep="\t:\t")
print(f"{a} ^ {b}", f"{a ^ b}", sep="\t:\t")
print(f"~{a}", f"{~a}", sep="\t:\t")
print(f"{a} << {b}", f"{a << b}", sep="\t:\t")
print(f"{a} >> {b}", f"{a >> b}", sep="\t:\t")
print("_" * 60)

print("Assignment Operators".center(50, "-"))
a = 10
b = 3
print(f"a = {a}", f"b = {b}", sep="\t:\t")
a += b
print(f"a += b", f"{a}", sep="\t:\t")
a -= b
print(f"a -= b", f"{a}", sep="\t:\t")
a *= b
print(f"a *= b", f"{a}", sep="\t:\t")
a /= b
print(f"a /= b", f"{a}", sep="\t:\t")
a %= b
print(f"a %= b", f"{a}", sep="\t:\t")
a **= b
print(f"a **= b", f"{a}", sep="\t:\t")
a //= b
print(f"a //= b", f"{a}", sep="\t:\t")
print("_" * 60)

print("Membership Operators".center(50, "-"))
list_ = [1, 2, 3, 4, 5]
print(f"{a} in {list_}", f"{a in list_}", sep="\t:\t")
print(f"{b} not in {list_}", f"{b not in list_}", sep="\t:\t")
print("_" * 60)

a = 4
b = a # b now refers to the same object as a in memory 

print("Identity Operators".center(50, "-"))
print(f"{a} is {b}", f"{a is b}", sep="\t:\t") # Checks if a and b refer to the same object in memory
print(f"{a} is not {b}", f"{a is not b}", sep="\t:\t") # Checks if a and b do not refer to the same object in memory
print("_" * 60)

print("Ternary Operator".center(50, "-"))
print(f"{a} if {a} > {b} else {b}", f"{a if a > b else b}", sep="\t:\t")
print("_" * 60)
