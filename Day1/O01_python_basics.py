'''
What are the Data types in Python?

Python has several built-in data types, including:
- Numeric types: int, float, complex
- Text type: str
- Boolean type: bool
- Binary types: bytes, bytearray, memoryview
'''

# Examples of each data type
print("Numeric types:".center(50, "-"))
print("Type are : int, float, complex")
num1 = 10
num2 = 3.14
num3 = 2 + 3j
num4 = 1e+3
print(num1, num2, num3, num4,sep="\t:\t")

print("string datatype:".center(50, "-"))
print("Type is : str")
str1 = "Hello"
str2 = 'World'
str3 = """This is a 
multiline string"""
print(str1, str2, str3,sep="\t:\t")

print("Boolean datatype:".center(50, "-"))
print("Type is : bool")
bool1 = True
bool2 = False
print(bool1, bool2,sep="\t:\t")

print("Binary datatype:".center(50, "-"))
print("Type are : bytes, bytearray, memoryview")
bin1 = b"Hello" # bytes literal
bin2 = bytearray(b"World") # bytearray object
bin3 = memoryview(bin2) # memoryview object ? : allows viewing and manipulating the bytearray without copying it
print(bin1, bin2, bin3,sep="\t:\t")