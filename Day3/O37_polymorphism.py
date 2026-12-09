from abc import ABC, abstractmethod


class Employee(ABC):
    def __init__(self, name):
        self.name = name

    @abstractmethod
    def do_job(self):
        pass


class Developer(Employee):
    def __init__(self, name, programming_language):
        super().__init__(name)
        self.programming_language = programming_language

    def do_job(self):
        print(f"{self.name} is writing code in {self.programming_language}")

class Manager(Employee):
    def __init__(self, name, department):
        super().__init__(name)
        self.department = department

    def do_job(self):
        print(f"{self.name} is managing the {self.department} department")

class Designer(Employee):
    def __init__(self, name, design_tool):
        super().__init__(name)
        self.design_tool = design_tool

    def do_job(self):
        print(f"{self.name} is designing using {self.design_tool}")
# Example usage
# emp = Employee("Charlie")

# dev = Developer("Alice", "Python")
# mgr = Manager("Bob", "HR")
# des = Designer("Charlie", "Photoshop")

# dev.do_job()
# mgr.do_job()
# des.do_job()

d1 = {'Developer': ('Alice', 'Python'),
      'Manager': ('Bob', 'HR'),
      'Designer': ('Charlie', 'Photoshop')}

emp_list = [eval(f"{cls.__name__}('{d1[cls.__name__][0]}', '{d1[cls.__name__][1]}')") for cls in Employee.__subclasses__()]

print("=" * 60)
for emp in emp_list:
    # print("type:", type(emp), "value:", emp)
    emp.do_job()
print("=" * 60)