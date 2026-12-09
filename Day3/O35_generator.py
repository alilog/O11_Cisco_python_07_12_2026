import time
# generator
def handle_customer(name):
    print(f"\t\t\tMr. {name} You have a jumbo loan offer please avail")
    yield f"Your call is important to us: {name}"
    print(f"\t\t\tThank you for your time, Mr. {name}")
    yield f"Our Executive will contact you soon, Mr. {name}"
    print(f"\t\t\tGoodbye, Mr. {name}")


for message in handle_customer("Sachin"):
    print("Say",message,sep="\t:\t")
    time.sleep(2)

print("=" * 60)


# Continue 
def say_loud():
    print("Tell me something loudly!")
    while True:
        message = (yield)
        print(f"You said loudly: {message}")
        if message.lower() == "stop":
            print("Stopping loud messages.")
            break

loud_sayer = say_loud()
next(loud_sayer)
loud_sayer.send("Apple!")
time.sleep(2)
loud_sayer.send("PineApple!")
time.sleep(2)
loud_sayer.send("IceApple!")
time.sleep(2)
loud_sayer.send("CustardApple!")
try:
    loud_sayer.send("STOP")
except StopIteration:
    print("Loud sayer stopped.")