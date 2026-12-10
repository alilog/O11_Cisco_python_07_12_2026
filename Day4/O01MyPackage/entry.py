'''
# illustration 1
import pack1.one

pack1.one.fun1()
pack1.one.fun11("Sachin")

'''
'''
# illustration 2
import pack1.one as p1 # alias for pack1.one

p1.fun1()
p1.fun11("Sachin")
'''

'''
# illustration 3
from pack1 import one

one.fun1()
one.fun11("Sachin")
'''

'''
# illustration 4
from pack1.one import fun1, fun11

fun1()
fun11("Rahul")
'''


'''
# illustration 5
from pack1.one import *

fun1()
fun11("Anil")
'''

'''
# illustration 6
# dynamic import of module
module_name = "pack1.one"
mod = __import__(module_name, fromlist=["fun1", "fun11"])

mod.fun1()
mod.fun11("Vijay")
'''

'''
# illustration 7

# import specific functions with alias
from pack1.one import fun1 as f1, fun11 as f11

f1()
f11("Suresh")
'''

'''
# illustration 8

# use importlib
import importlib

module_name = "pack1.one"
mod = importlib.import_module(module_name)

mod.fun1()
mod.fun11("Ramesh")
'''



# from pack2.apple import fun_apple, fun_apple2
# from pack2.orange import fun_orange, fun_orange2
'''
from pack2 import *

fun_orange()
# fun_orange2()
fun_apple()
fun_apple2()
'''


from pack2 import fun_apple, fun_apple2, fun_orange,fun_orange2

fun_orange()
fun_orange2()
fun_apple()
fun_apple2()

