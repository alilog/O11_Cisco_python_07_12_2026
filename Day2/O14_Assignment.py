

from pprint import pprint


a = 'A'
b= 65
print(fr"a: {a}",fr"ord(a) : ord(a)",sep = "\t||\t")
print(fr"b: {b}",fr"chr(b) : chr(b)",sep = "\t||\t")    

'''
output expected
[(A,65),(B,66),.....,(Z,90)]
[(a,97),(b,98),.....,(z,122)]
'''

uppercase = [(chr(i), i) for i in range(ord('A'), ord('Z')+1)]
lowercase = [(chr(i), i) for i in range(ord('a'), ord('z')+1)]
print("Uppercase:", uppercase)
print("Lowercase:", lowercase)

difference = ord('a') - ord('A')
print("Difference between lowercase and uppercase ASCII values:", difference)
upper_lower = [(fr"{i}->{chr(i)}", fr"{i + difference}->{chr(i + difference)}") for i in range(ord('A'), ord('E')+1)]
print("Uppercase to Lowercase mapping:", upper_lower)

# ten temperatures in Celsius 
temperatures_celsius = [0, 10, 15, 20, 25, 30, 35, 40, 45, 50]
# formula to convert Celsius to Fahrenheit: F = C * 9/5 + 32


def celsius_to_fahrenheit(celsius):
    return celsius * 9/5 + 32

temperatures_fahrenheit = [celsius_to_fahrenheit(c) for c in temperatures_celsius]
# temperatures_fahrenheit =None
print("Celsius to Fahrenheit mapping:", temperatures_fahrenheit)

# Example of multiplication table for 2
two_table = [f"2 * {i} = {2 * i}" for i in range(1, 11)]

pprint(two_table,width=20)

'''
2 * 1 = 2
2 * 2 = 4
2 * 3 = 6
2 * 4 = 8
2 * 5 = 10
2 * 6 = 12
2 * 7 = 14
2 * 8 = 16
2 * 9 = 18
2 * 10 = 20
'''
print("=" * 60)
for temp in zip(temperatures_celsius, temperatures_fahrenheit):
    print(temp)
print("=" * 60)
