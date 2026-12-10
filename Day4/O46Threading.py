'''
What is a thread?
A thread is the smallest unit of execution within a process. 
It allows a program to perform multiple tasks concurrently, sharing the same memory space but having its own execution context.

Advantages of using threads:
- Improved application responsiveness.
- Efficient use of system resources.
- Simplified program structure for concurrent tasks.


Terminology related to threads:
- Thread: The smallest unit of execution within a process.
- Process: An instance of a running program that can contain multiple threads.
- Concurrency: The ability of a system to execute multiple tasks simultaneously.
- Synchronization: Mechanisms to control the access of multiple threads to shared resources.
- Deadlock: A situation where two or more threads are unable to proceed because each is waiting for the other to release resources.
- Race Condition: A situation where the behavior of a program depends on the relative timing of threads, leading to unpredictable results.

Other important concepts:
TID : Thread ID, a unique identifier assigned to each thread within a process.
Context Switch: The process of storing and restoring the state of a thread so that execution can be resumed from the same point at a later time.
Mutex: A mutual exclusion object used to prevent multiple threads from simultaneously accessing a shared resource.
Semaphore: A synchronization primitive that controls access to a shared resource by multiple threads through the use of a counter.

Threadpool: A collection of pre-instantiated threads that are ready to execute tasks, allowing for efficient management of concurrent execution without the overhead of creating and destroying threads repeatedly.
'''

'''
convert all thread print as loggers
'''

import threading
import time
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(threadName)s - %(message)s')
# we can configure the logger to write to a file, change the log level, or modify the log format as needed.


def fun1(num):
    t_id = threading.get_native_id()
    for i in range(num):
        time.sleep(1)
        logging.info(f"[fun1 Thread is running iteration {i} : tid = {t_id}]")

def fun2(num):
    t_id = threading.get_native_id()
    for i in range(num):
        time.sleep(1)
        logging.info(f"[fun2 Thread is running iteration {i} : tid = {t_id}]")


if __name__ == "__main__":
    t_id = threading.get_native_id()
    t1 = threading.Thread(target=fun1, args=(5,))
    t2 = threading.Thread(target=fun2, args=(5,))

    t1.start()
    t2.start()
    for i in range(5):
        time.sleep(1)
        logging.info(f"[Main Thread is running iteration {i} : tid = {t_id}]")

    t1.join()
    t2.join()
    logging.info("[Both threads have finished execution.]")
