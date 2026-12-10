def fun1():
    print("Function fun1 from pack1.one")

def fun11(name):
    print("Function fun11 from pack1.one ", name)


if __name__ == "__main__":
    fun1()
    fun11("Test")
    print("This is pack1.one and module loaded as [", __name__, "]")