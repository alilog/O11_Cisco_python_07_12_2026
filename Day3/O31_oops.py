'''
This script demonstrates the basics of Object-Oriented Programming (OOP) in Python.
OOP allows you to model real-world entities using classes and objects.

Topics covered:
- Classes and objects
- Attributes and methods
- Inheritance
- Polymorphism
- Encapsulation
- Abstraction
'''

class CA:
    def __init__(self): # Constructor method called when an object is created : Resurce Acquisition jobs
        print("Constructor called id : ", id(self))

    def fun(this):
        print("This is a method inside class CA id : ",id(this))

    def fun2(_var):
        print("This is another method inside class CA id : ", id(_var))

    def fun3(self):
        print("This is the third method inside class CA id : ", id(self))
    


print("=" * 60)
obj = CA()
print(" obj id : ", id(obj))
print("=" * 60)
CA.fun(obj)
obj.fun()
print("=" * 60)
CA.fun2(obj)
obj.fun2()
print("=" * 60)
CA.fun3(obj)
obj.fun3()
print("=" * 60)