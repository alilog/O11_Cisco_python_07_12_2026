# Magic methods
# __init__ and __str__ are examples of magic methods
class CComplex:
    def __init__(self, real=0.0, imag=0.0):
        self.__real = real
        self.__imag = imag

    # property for Real part of the complex number
    def get_real(self):
        return self.__real

    def set_real(self, real):
        self.__real = real

    Real = property(get_real, set_real)

    # property for Imaginary part of the complex number
    @property
    def Imag(self):
        return self.__imag

    @Imag.setter
    def Imag(self, imag):
        self.__imag = imag

    def __add__(self, other):
        return CComplex(self.__real + other.__real, self.__imag + other.__imag)

    def __str__(self):
        return f"{self.__real} {'+' if self.__imag >= 0 else '-'} {abs(self.__imag)}i"

c1 = CComplex(1.2,4.5)
c2 = CComplex(3.4,-2.1)
real = c1.get_real()
c1.set_real(5.6)

x = c1.Real # calls c1.get_real() via the property
c1.Real = 7.8 # calls c1.set_real(7.8) via the property

y = c1.Imag # calls c1.get_imag() via the property
c1.Imag = 9.0 # calls c1.set_imag(9.0) via the property

# print(c1.__real)
# print(c1.__imag)
print(c1)
print(c1.__str__())
print(c2)
print(c2.__str__())
print(x)
print(y)
print("=" * 60)
c3 = c1 + c2
print(c1)
print(c2)
print('_'* 20)
print(c3)
print('='* 20)
print('='* 20)

    