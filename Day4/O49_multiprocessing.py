'''
what is multiprocessing?
Multiprocessing is a module in Python that allows the creation of multiple processes, enabling parallel execution of tasks to take advantage of multiple CPU cores.
'''

import multiprocessing
import time
import os


def fun1(num):
    pid = multiprocessing.current_process().pid
    p_id = os.getpid()
    """fun1 function to be executed in a separate process."""
    for i in range(num):
        print(f"fun1 {num} is running iteration {i}. PID: {pid}, OS PID: {p_id}")
        time.sleep(1)

def fun2(num):
    pid = multiprocessing.current_process().pid
    p_id = os.getpid()
    """fun2 function to be executed in a separate process."""
    for i in range(num):
        print(f"\t\t\tfun2 {num} is running iteration {i}. PID: {pid}, OS PID: {p_id}")
        time.sleep(1)

if __name__ == "__main__":
    p1 = multiprocessing.Process(target=fun1, args=(5,))
    p2 = multiprocessing.Process(target=fun2, args=(5,))

    p1.start()
    p2.start()

    p1.join()
    p2.join()
    print("Both processes have finished execution.")