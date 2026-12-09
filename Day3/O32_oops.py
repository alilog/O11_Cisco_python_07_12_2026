class CA:
    def __init__(self): 
        self.x=100 # object attribute : public
        self.y=200 # another object attribute : public
        self.__c = 900 # private object attribute : private
        print("Constructor")

    def fun(self):
        print(f"CA::fun x = {self.x} y = {self.y}")


obj = CA()
print("dict of obj before calling fun: ", obj.__dict__)
obj.fun()
obj.x=888
print("dict of obj after modifying x: ", obj.__dict__)
obj.z =999 # expando object attribute
print("dict of obj after adding z: ", obj.__dict__)

res = obj.y
print("res = ", res)

try:
    res1 = obj.name
    print("res1 = ", res1)
except AttributeError as e:
    print("Error: ", e)

try:
    j = obj.__c
    print("j = ", j)
except AttributeError as e:
    print("Error: ", e)

print("dict of obj at the end: ", obj._CA__c)