'''
custom context manager using oops

A custom context manager can be created using a class with __enter__ and __exit__ methods.

1) let the constructor (__init__) accept the file name and mode as arguments.
2) implement the __enter__ method to open the file and return the file object.
3) implement the __exit__ method to close the file.
4) guard against exceptions in the __exit__ method.
5) also guard with __main__ to run the code only when the script is executed directly.
6) use the custom context manager to open and work with files.
7) [provide methods to read and write to the file within the context manager.]
8) handle file operations safely within the context manager.


'''

class CustomFileManager:
    def __init__(self, file_name, mode):
        self.file_name = file_name
        self.mode = mode
        self.file = None
        self.closed = False

    def write(self, data):
        if self.file and not self.file.closed:
            self.file.write(data)

    def read(self):
        if self.file and not self.file.closed:
            return self.file.read() 
        
    def __enter__(self):
        print(f"Opening file: {self.file_name} in mode: {self.mode}")
        self.file = open(self.file_name, self.mode, encoding="utf-8")
        return self.file

    def __exit__(self, exc_type, exc_value, traceback):
        print(f"Closing file: {self.file_name}")
        if self.file:
            self.file.close()
            self.closed = True
        if exc_type is not None:
            print(f"Exception: {exc_type}, {exc_value}")
        return True  # Suppress exceptions

if __name__ == "__main__":
    with CustomFileManager("test.txt", "w") as f:
        f.write("Hello, World!")
    print("=" * 60)

    with CustomFileManager("test.txt", "r") as f:
        content = f.read()
        print(content)
    print("=" * 60)