import threading
import time

x = 0
y = 0


def add(lck):
    global x, y
    x , y = 1,1
    while x<=5:
        time.sleep(1)
        x += 1
        print(f"[add x = {x}]")
    lck.acquire()
    while y<=10:
        time.sleep(1)
        y += 1
        print(f"[add y = {y}]")
    lck.release()

def sub(lck):
    global x, y
    x , y = -1,-1
    lck.acquire()
    while y>=-10:
        time.sleep(1)
        y -= 1
        print(f"\t\t\t[sub y = {y}]")
    lck.release()
    while x>=-5:
        time.sleep(1)
        x -= 1
        print(f"\t\t\t[sub x = {x}]")


if __name__ == "__main__":
    lck = threading.Lock() # Created a lock of type : mutex
    t1 = threading.Thread(target=add, args=(lck,))
    t2 = threading.Thread(target=sub, args=(lck,))
    t1.start()
    t2.start()
    t1.join()
    t2.join()
    print(f"Final values: x = {x}, y = {y}")