

class Cat:
    def __init__(self,name  ):
        self.name = name
        print(f"A cat named {self.name} has been created"  )

    def make_sound(self):
        print(f"Cat says Meow")

st1 = 'Cat'
st2 = 'Whiskers'
str_1 = f"{st1}('{st2}')"

print(str_1)

obj = eval(str_1)
obj.make_sound()