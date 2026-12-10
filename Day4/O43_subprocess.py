'''
What are subprocesses?

Subprocesses are separate processes that are spawned by a parent process. In Python, the `subprocess` module allows you to spawn new processes, connect to their input/output/error pipes, and obtain their return codes. This is useful for running external commands and programs from within a Python script.

Example usage:
```python
import subprocess

# Run a simple command
result = subprocess.run(["echo", "Hello, World!"], capture_output=True, text=True)
print(result.stdout)
```
'''
# let us run some subprocess commands for windows
import subprocess
import time

# illustraion 1

# Run a simple command
result = subprocess.run(["echo", "Hello, Windows!"], capture_output=True, text=True, shell=True)
print(result.stdout)

time.sleep(3)
# Run another command
result = subprocess.run(["dir"], capture_output=True, text=True, shell=True)
print(result.stdout)
print("=" * 60)

# illustration 2
# run 2 subrocess and get results from one to another through pipe
p1 = subprocess.Popen(["echo", "p1 created Hello, Cisco!"], stdout=subprocess.PIPE, text=True, shell=True)
p2 = subprocess.Popen(["findstr", "Cisco"], stdin=p1.stdout, stdout=subprocess.PIPE, text=True, shell=True)
p1.stdout.close()  # Allow p1 to receive a SIGPIPE if p2 exits.
output = p2.communicate()[0]
print("Output from pipe: p2 :")
print(output)