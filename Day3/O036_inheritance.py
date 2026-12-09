# inheritance examples in Python: single and multiple inheritance
class Animal:
    def __init__(self):
        self.age = 1000
        print("An animal is created")

class Cat(Animal): # Is-A animal
    def __init__(self):
        super().__init__()
        print("A cat is created")

    def display_age(self):
        print(f"The cat's age is: {self.age}")

cat =  Cat()
cat.display_age()

print(cat.__dict__) # dunder dictionary showing instance attributes
print("=" * 60 )

# single inheritance example with Employee and Manager
class Employee:
    def __init__(self, name):
        self.name = name
        print("An employee is created")

    def display_name(self):
        print(f"The employee's name is: {self.name}")

class Manager(Employee): # Is-A employee
    def __init__(self, name, department):
        super().__init__(name)
        self.department = department
        print("A manager is created")

manager = Manager("Alice", "HR")
print(manager.__dict__)
manager.display_name()
print(f"The manager's department is: {manager.department}")

print("=" * 60 )

# multiple inheritance example
class Motor:
    def __init__(self, brand):
        self.brand = brand
        print("A motor is created")

    def display_brand(self):
        print(f"The motor's brand is: {self.brand}")

class Engine:
    def __init__(self, horsepower):
        self.horsepower = horsepower
        print("An engine is created")

    def display_horsepower(self):
        print(f"The engine's horsepower is: {self.horsepower}")

class Car(Motor, Engine): # Is-A motor and engine
    def __init__(self, brand, horsepower):
        Motor.__init__(self, brand)
        Engine.__init__(self, horsepower)
        print("A car is created")

car = Car("Toyota", 200)
print(car.__dict__)
car.display_brand()
car.display_horsepower()
